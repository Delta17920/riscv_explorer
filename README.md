# RISC-V Instruction Set Explorer

A Python tool that parses, cross-references, and visualizes the RISC-V extension landscape - built as a submission for the RISC-V Mentorship Coding Challenge.

## What it does

| Tier | Description |
|------|-------------|
| **Tier 1** | Parses `instr_dict.json` from the RISC-V Extensions Landscape repo, groups instructions by extension tag, prints a summary table, and identifies instructions shared across multiple extensions |
| **Tier 2** | Clones the official RISC-V ISA Manual, scans all AsciiDoc source files, and cross-references extension names against the JSON catalog - reporting matched, JSON-only, and manual-only extensions |
| **Tier 3** | Builds a text-based adjacency graph showing which extensions share instructions |

## Output

```
========================================
TIER 1: Instruction Set Parsing
========================================
Extension Tag        | Count      | Example
-------------------------------------------------------
rv32_c               | 1          | e.g. C_JAL
rv32_c_f             | 4          | e.g. C_FLW
rv32_d_zfa           | 2          | e.g. FMVH_X_D
rv32_zk              | 10         | e.g. AES32DSI
rv32_zkn             | 10         | e.g. AES32DSI
rv32_zknd            | 2          | e.g. AES32DSI
rv32_zkne            | 2          | e.g. AES32ESI
rv32_zknh            | 6          | e.g. SHA512SIG0H
rv64_a               | 11         | e.g. AMOADD_D
rv64_c               | 10         | e.g. C_ADDIW
rv64_d               | 6          | e.g. FCVT_D_L
rv64_f               | 4          | e.g. FCVT_L_S
rv64_h               | 3          | e.g. HLV_D
rv64_i               | 15         | e.g. ADDIW
rv64_m               | 5          | e.g. DIVUW
rv64_q               | 4          | e.g. FCVT_L_Q
rv64_q_zfa           | 2          | e.g. FMVH_X_Q
rv64_zacas           | 1          | e.g. AMOCAS_Q
rv64_zba             | 5          | e.g. ADD_UW
rv64_zbb             | 9          | e.g. CLZW
rv64_zbkb            | 5          | e.g. PACKW
rv64_zbp             | 5          | e.g. GORCI
rv64_zbs             | 4          | e.g. BCLRI
rv64_zcb             | 1          | e.g. C_ZEXT_W
rv64_zfh             | 4          | e.g. FCVT_H_L
rv64_zk              | 16         | e.g. AES64DS
rv64_zkn             | 16         | e.g. AES64DS
rv64_zknd            | 5          | e.g. AES64DS
rv64_zkne            | 4          | e.g. AES64ES
rv64_zknh            | 4          | e.g. SHA512SIG0
rv64_zkr             | 1          | e.g. CSRRAND64
rv64_zks             | 5          | e.g. PACKW
rv_a                 | 11         | e.g. AMOADD_W
rv_c                 | 23         | e.g. C_ADD
rv_c_d               | 4          | e.g. C_FLD
rv_d                 | 26         | e.g. FADD_D
rv_d_zfa             | 8          | e.g. FCVTMOD_W_D
rv_d_zfhmin          | 2          | e.g. FCVT_D_H
rv_f                 | 26         | e.g. FADD_S
rv_f_zfa             | 7          | e.g. FLEQ_S
rv_h                 | 13         | e.g. HFENCE_GVMA
rv_i                 | 37         | e.g. ADD
rv_m                 | 8          | e.g. DIV
rv_q                 | 30         | e.g. FADD_Q
rv_q_zfa             | 7          | e.g. FLEQ_Q
rv_q_zfhmin          | 2          | e.g. FCVT_H_Q
rv_s                 | 2          | e.g. SFENCE_VMA
rv_sdext             | 1          | e.g. DRET
rv_smrnmi            | 1          | e.g. MNRET
rv_ssctr             | 1          | e.g. SCTRCLR
rv_svinval           | 3          | e.g. SFENCE_INVAL_IR
rv_svinval_h         | 2          | e.g. HINVAL_GVMA
rv_system            | 2          | e.g. MRET
rv_u                 | 1          | e.g. URET
rv_v                 | 627        | e.g. VAADD_VV
rv_zabha             | 18         | e.g. AMOADD_B
rv_zabha_zacas       | 2          | e.g. AMOCAS_B
rv_zacas             | 2          | e.g. AMOCAS_D
rv_zalasr            | 8          | e.g. LB_AQ
rv_zawrs             | 2          | e.g. WRS_NTO
rv_zba               | 3          | e.g. SH1ADD
rv_zbb               | 17         | e.g. ANDN
rv_zbc               | 3          | e.g. CLMUL
rv_zbkb              | 7          | e.g. ANDN
rv_zbkc              | 2          | e.g. CLMUL
rv_zbkx              | 2          | e.g. XPERM4
rv_zbp               | 1          | e.g. XPERM16
rv_zbs               | 4          | e.g. BCLR
rv_zcb               | 11         | e.g. C_LBU
rv_zcmop             | 1          | e.g. C_MOP_N
rv_zcmp              | 6          | e.g. CM_MVA01S
rv_zcmt              | 1          | e.g. CM_JALT
rv_zfbfmin           | 2          | e.g. FCVT_BF16_S
rv_zfh               | 22         | e.g. FADD_H
rv_zfh_zfa           | 7          | e.g. FLEQ_H
rv_zfhmin            | 6          | e.g. FCVT_H_S
rv_zibi              | 2          | e.g. BEQI
rv_zicbo             | 4          | e.g. CBO_CLEAN
rv_zicfiss           | 2          | e.g. SSAMOSWAP_D
rv_zicond            | 2          | e.g. CZERO_EQZ
rv_zicsr             | 6          | e.g. CSRRC
rv_zifencei          | 1          | e.g. FENCE_I
rv_zimop             | 2          | e.g. MOP_R_N
rv_zk                | 15         | e.g. ANDN
rv_zkn               | 15         | e.g. ANDN
rv_zknh              | 4          | e.g. SHA256SIG0
rv_zkr               | 1          | e.g. CSRRAND
rv_zks               | 15         | e.g. ANDN
rv_zksed             | 2          | e.g. SM4ED
rv_zksh              | 2          | e.g. SM3P0
rv_zvabd             | 5          | e.g. VABD_VV
rv_zvbb              | 16         | e.g. VANDN_VV
rv_zvbc              | 4          | e.g. VCLMUL_VV
rv_zvfbdot32f        | 1          | e.g. VFBDOT_VV
rv_zvfbfmin          | 2          | e.g. VFNCVTBF16_F_F_W
rv_zvfbfwma          | 2          | e.g. VFWMACCBF16_VF
rv_zvfofp4min        | 1          | e.g. VFEXT_VF2
rv_zvfofp8min        | 3          | e.g. VFNCVT_F_F_Q
rv_zvfqbdot8f        | 2          | e.g. VFQBDOT_ALT_VV
rv_zvfqldot8f        | 2          | e.g. VFQLDOT_ALT_VV
rv_zvfwbdot16bf      | 1          | e.g. VFWBDOT_VV
rv_zvfwldot16bf      | 1          | e.g. VFWLDOT_VV
rv_zvkg              | 2          | e.g. VGHSH_VV
rv_zvkn              | 23         | e.g. VAESDF_VS
rv_zvkned            | 11         | e.g. VAESDF_VS
rv_zvknha            | 3          | e.g. VSHA2CH_VV
rv_zvknhb            | 3          | e.g. VSHA2CH_VV
rv_zvks              | 14         | e.g. VANDN_VV
rv_zvksed            | 3          | e.g. VSM4K_VI
rv_zvksh             | 2          | e.g. VSM3C_VI
rv_zvqbdot8i         | 2          | e.g. VQBDOTS_VV
rv_zvqdotq           | 7          | e.g. VQDOT_VV
rv_zvqldot8i         | 2          | e.g. VQLDOTS_VV
rv_zvzip             | 5          | e.g. VPAIRE_VV

[*] Instructions belonging to multiple extensions:
  - AES32DSI belongs to: rv32_zknd, rv32_zk, rv32_zkn
  - AES32DSMI belongs to: rv32_zknd, rv32_zk, rv32_zkn
  - AES32ESI belongs to: rv32_zkne, rv32_zk, rv32_zkn
  - AES32ESMI belongs to: rv32_zkne, rv32_zk, rv32_zkn
  - AES64DS belongs to: rv64_zknd, rv64_zkn, rv64_zk
  ... and 68 more.

========================================
TIER 2: ISA Manual Cross-Reference
========================================
[*] ISA Manual already cloned.
[*] Scanning AsciiDoc files...

[*] Cross-Reference Report:
  - Matched Extensions : 55
  - In JSON only       : 30
  - In Manual only     : 317

[*] Extensions in JSON but missing in Manual (Possible Mismatches):
c_d, c_f, d_zfa, d_zfhmin, f_zfa, h, i, q_zfa, q_zfhmin, s, sdext, svinval_h, u, zabha_zacas, zbp, zfh_zfa, zibi, zicbo, zvabd, zvfbdot32f, zvfofp4min, zvfofp8min, zvfqbdot8f, zvfqldot8f, zvfwbdot16bf, zvfwldot16bf, zvqbdot8i, zvqdotq, zvqldot8i, zvzip

========================================
TIER 3: Adjacency Graph (Shared Instructions)
========================================
Text-based representation of connected extensions:
  rv32_zk <--> rv32_zkn, rv32_zknd, rv32_zkne, rv32_zknh
  rv32_zkn <--> rv32_zk, rv32_zknd, rv32_zkne, rv32_zknh
  rv32_zknd <--> rv32_zk, rv32_zkn
  rv32_zkne <--> rv32_zk, rv32_zkn
  rv32_zknh <--> rv32_zk, rv32_zkn
  rv64_zbb <--> rv64_zbkb, rv64_zk, rv64_zkn, rv64_zks
  rv64_zbkb <--> rv64_zbb, rv64_zk, rv64_zkn, rv64_zks
  rv64_zk <--> rv64_zbb, rv64_zbkb, rv64_zkn, rv64_zknd, rv64_zkne, rv64_zknh, rv64_zks
  rv64_zkn <--> rv64_zbb, rv64_zbkb, rv64_zk, rv64_zknd, rv64_zkne, rv64_zknh, rv64_zks
  rv64_zknd <--> rv64_zk, rv64_zkn, rv64_zkne
  rv64_zkne <--> rv64_zk, rv64_zkn, rv64_zknd
  rv64_zknh <--> rv64_zk, rv64_zkn
  rv64_zks <--> rv64_zbb, rv64_zbkb, rv64_zk, rv64_zkn
  rv_zbb <--> rv_zbkb, rv_zk, rv_zkn, rv_zks
  rv_zbc <--> rv_zbkc, rv_zk, rv_zkn, rv_zks
  rv_zbkb <--> rv_zbb, rv_zk, rv_zkn, rv_zks
  rv_zbkc <--> rv_zbc, rv_zk, rv_zkn, rv_zks
  rv_zbkx <--> rv_zk, rv_zkn, rv_zks
  rv_zk <--> rv_zbb, rv_zbc, rv_zbkb, rv_zbkc, rv_zbkx, rv_zkn, rv_zknh, rv_zks
  rv_zkn <--> rv_zbb, rv_zbc, rv_zbkb, rv_zbkc, rv_zbkx, rv_zk, rv_zknh, rv_zks
  rv_zknh <--> rv_zk, rv_zkn
  rv_zks <--> rv_zbb, rv_zbc, rv_zbkb, rv_zbkc, rv_zbkx, rv_zk, rv_zkn, rv_zksed, rv_zksh
  rv_zksed <--> rv_zks
  rv_zksh <--> rv_zks
  rv_zvbb <--> rv_zvkn, rv_zvks
  rv_zvkn <--> rv_zvbb, rv_zvkned, rv_zvknha, rv_zvknhb, rv_zvks
  rv_zvkned <--> rv_zvkn
  rv_zvknha <--> rv_zvkn, rv_zvknhb
  rv_zvknhb <--> rv_zvkn, rv_zvknha
  rv_zvks <--> rv_zvbb, rv_zvkn, rv_zvksed, rv_zvksh
  rv_zvksed <--> rv_zvks
  rv_zvksh <--> rv_zvks


TESTS:

  test_already_normalized (test_explorer.TestNormalizeTag.test_already_normalized) ... ok
  test_capitalized_extension (test_explorer.TestNormalizeTag.test_capitalized_extension) ... ok
  test_rv32_prefix (test_explorer.TestNormalizeTag.test_rv32_prefix) ... ok
  test_rv64_prefix (test_explorer.TestNormalizeTag.test_rv64_prefix) ... ok
  test_rv_prefix (test_explorer.TestNormalizeTag.test_rv_prefix) ... ok
  test_single_letter (test_explorer.TestNormalizeTag.test_single_letter) ... ok
  test_list_extension (test_explorer.TestProcessTier1.test_list_extension) ... ok
  test_missing_extension_key (test_explorer.TestProcessTier1.test_missing_extension_key) ... ok
  test_multi_extension_instruction (test_explorer.TestProcessTier1.test_multi_extension_instruction) ... ok
  test_returns_defaultdict (test_explorer.TestProcessTier1.test_returns_defaultdict) ... ok
  test_string_extension (test_explorer.TestProcessTier1.test_string_extension) ... ok
  
  ----------------------------------------------------------------------
  Ran 11 tests in 0.001s
  
  OK
```

## Setup

**Requirements:** Python 3.8+, Git

```bash
# 1. Clone this repo
git clone https://github.com/Delta17920/riscv-explorer.git
cd riscv-explorer

# 2. Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# 3. Install dependencies
pip install requests
```

## Usage

```bash
# Run the full explorer (all three tiers)
python explorer.py

# Run tests
python -m unittest test_explorer.py -v
```

> **Note:** Tier 2 clones the RISC-V ISA Manual (~1.85 MB) on first run into a `riscv-isa-manual/` folder. Subsequent runs skip the clone.

## Project Structure

```
riscv-explorer/
├── explorer.py          # Main program (Tier 1, 2, 3)
├── test_explorer.py     # Unit tests
├── .gitignore
└── README.md
```

## Design Decisions

**Normalization (`normalize_tag`):**
Extension tags differ between sources — the JSON uses `rv_zba`, `rv32_zkn`, `rv64_zba` while the ISA manual uses `Zba`, `Zicsr`, `M`. The normalizer strips `rv_`, `rv32_`, `rv64_` prefixes with a single regex (`re.sub(r'^rv\d*_', '', tag)`) and lowercases everything. This reduced the "JSON only" mismatch count from 61 (naive approach) down to 30 (real mismatches).

**Extension regex (Tier 2):**
The pattern `\b(?:Z[a-z0-9]+|S[a-z0-9]+|M|A|F|D|Q|C|V)\b` targets standard RISC-V extension naming conventions in AsciiDoc files. The "manual only" count is high (317) because the manual mentions many extensions in prose not yet in the JSON catalog.

**Adjacency graph (Tier 3):**
Built by inverting the extension→instruction map to instruction→extensions, then connecting any two extensions that share at least one instruction.

**Remaining mismatches (30 JSON-only extensions):**
Mostly newer/experimental extensions (`zvqdotq`, `zvzip`, `zibi`, `zvfbdot32f`, etc.) not yet formally documented in the manual, and compound tags like `zabha_zacas` or `d_zfhmin` that represent intersections rather than standalone extensions.

## Dependencies

| Package | Purpose |
|---------|---------|
| `requests` | Fetches `instr_dict.json` from GitHub |
| `subprocess` | Clones the ISA Manual repo |
| `re`, `collections`, `os` | Standard library - no install needed |
