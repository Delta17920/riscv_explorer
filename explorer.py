import json
import requests
import os
import subprocess
import re
from collections import defaultdict

# --- CONFIGURATION ---
JSON_URL = "https://raw.githubusercontent.com/rpsene/riscv-extensions-landscape/main/src/instr_dict.json"
REPO_URL = "https://github.com/riscv/riscv-isa-manual.git"
MANUAL_DIR = "riscv-isa-manual"


def fetch_json():
    print("[*] Fetching instr_dict.json...")
    response = requests.get(JSON_URL)
    response.raise_for_status()
    return response.json()


def normalize_tag(tag):
    """
    Normalizes extension tags for cross-reference comparison.
    Handles prefixes like rv_, rv32_, rv64_ and lowercases everything.
    Examples: rv_zba -> zba, rv32_zkn -> zkn, Zicsr -> zicsr, M -> m
    """
    tag = tag.lower().strip()
    tag = re.sub(r'^rv\d*_', '', tag)  # strips rv_, rv32_, rv64_
    return tag


# ==========================================
# TIER 1: Instruction Set Parsing
# ==========================================
def process_tier_1(data):
    print("\n" + "=" * 40 + "\nTIER 1: Instruction Set Parsing\n" + "=" * 40)

    ext_to_instr = defaultdict(list)
    multi_ext_instrs = []

    for instr, details in data.items():
        # 'extension' can be a list or a bare string — normalize to list
        exts = details.get("extension", [])
        if isinstance(exts, str):
            exts = [exts]

        for ext in exts:
            ext_to_instr[ext].append(instr)

        if len(exts) > 1:
            multi_ext_instrs.append((instr, exts))

    # Summary table
    print(f"{'Extension Tag':<20} | {'Count':<10} | {'Example'}")
    print("-" * 55)
    for ext, instrs in sorted(ext_to_instr.items()):
        print(f"{ext:<20} | {len(instrs):<10} | e.g. {instrs[0].upper()}")

    print("\n[*] Instructions belonging to multiple extensions:")
    for instr, exts in multi_ext_instrs[:5]:
        print(f"  - {instr.upper()} belongs to: {', '.join(exts)}")
    if len(multi_ext_instrs) > 5:
        print(f"  ... and {len(multi_ext_instrs) - 5} more.")

    return ext_to_instr


# ==========================================
# TIER 2: Cross-Reference with ISA Manual
# ==========================================
def process_tier_2(json_extensions):
    print("\n" + "=" * 40 + "\nTIER 2: ISA Manual Cross-Reference\n" + "=" * 40)

    # Clone the manual repo if not already present
    if not os.path.exists(MANUAL_DIR):
        print("[*] Cloning RISC-V ISA Manual (depth 1)...")
        subprocess.run(["git", "clone", "--depth", "1", REPO_URL], check=True)
    else:
        print("[*] ISA Manual already cloned.")

    manual_extensions = set()
    src_dir = os.path.join(MANUAL_DIR, "src")

    # Matches standard extension names: Zba, Zicsr, Svnapot, M, A, F, D, Q, C, V, etc.
    ext_pattern = re.compile(r'\b(?:Z[a-z0-9]+|S[a-z0-9]+|M|A|F|D|Q|C|V)\b')

    print("[*] Scanning AsciiDoc files...")
    for root, _, files in os.walk(src_dir):
        for file in files:
            if file.endswith(".adoc"):
                with open(os.path.join(root, file), 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    matches = ext_pattern.findall(content)
                    manual_extensions.update([normalize_tag(m) for m in matches])

    # Normalize all JSON extension tags before comparing
    normalized_json_exts = {normalize_tag(ext) for ext in json_extensions.keys()}

    matched = normalized_json_exts.intersection(manual_extensions)
    json_only = normalized_json_exts - manual_extensions
    manual_only = manual_extensions - normalized_json_exts

    print("\n[*] Cross-Reference Report:")
    print(f"  - Matched Extensions : {len(matched)}")
    print(f"  - In JSON only       : {len(json_only)}")
    print(f"  - In Manual only     : {len(manual_only)}")

    print("\n[*] Extensions in JSON but missing in Manual (Possible Mismatches):")
    print(", ".join(sorted(json_only)) if json_only else "None")


# ==========================================
# TIER 3: Adjacency Graph (Shared Instructions)
# ==========================================
def process_tier_3_graph(ext_to_instr):
    print("\n" + "=" * 40 + "\nTIER 3: Adjacency Graph (Shared Instructions)\n" + "=" * 40)

    # Invert the map: instruction -> list of extensions that contain it
    instr_to_ext = defaultdict(list)
    for ext, instrs in ext_to_instr.items():
        for instr in instrs:
            instr_to_ext[instr].append(ext)

    # Build adjacency: two extensions are connected if they share at least one instruction
    adjacency = defaultdict(set)
    for exts in instr_to_ext.values():
        if len(exts) > 1:
            for i in range(len(exts)):
                for j in range(i + 1, len(exts)):
                    adjacency[exts[i]].add(exts[j])
                    adjacency[exts[j]].add(exts[i])

    if not adjacency:
        print("No shared instructions found between extensions.")
        return

    print("Text-based representation of connected extensions:")
    for ext, neighbors in sorted(adjacency.items()):
        print(f"  {ext} <--> {', '.join(sorted(neighbors))}")


# ==========================================
# ENTRY POINT
# ==========================================
if __name__ == "__main__":
    raw_data = fetch_json()
    ext_dict = process_tier_1(raw_data)
    process_tier_2(ext_dict)
    process_tier_3_graph(ext_dict)