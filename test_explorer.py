import unittest
import io
import sys
from collections import defaultdict
from explorer import normalize_tag, process_tier_1


class TestNormalizeTag(unittest.TestCase):
    """Tests for the normalize_tag helper."""

    def test_rv_prefix(self):
        self.assertEqual(normalize_tag("rv_zba"), "zba")

    def test_rv32_prefix(self):
        # rv32_ must be stripped, not just rv_
        self.assertEqual(normalize_tag("rv32_zkn"), "zkn")

    def test_rv64_prefix(self):
        self.assertEqual(normalize_tag("rv64_zba"), "zba")

    def test_capitalized_extension(self):
        self.assertEqual(normalize_tag("Zicsr"), "zicsr")

    def test_single_letter(self):
        self.assertEqual(normalize_tag("M"), "m")

    def test_already_normalized(self):
        self.assertEqual(normalize_tag("zba"), "zba")


class TestProcessTier1(unittest.TestCase):
    """Tests for instruction grouping logic."""

    def setUp(self):
        self.held = sys.stdout
        sys.stdout = io.StringIO()

    def tearDown(self):
        sys.stdout = self.held

    def test_list_extension(self):
        # Standard case: extension is a list
        mock_data = {
            "add": {"extension": ["rv_i", "rv_m"]},
            "sub": {"extension": ["rv_i"]},
        }
        result = process_tier_1(mock_data)
        self.assertIn("rv_i", result)
        self.assertIn("rv_m", result)
        self.assertIn("add", result["rv_i"])
        self.assertIn("add", result["rv_m"])
        self.assertEqual(len(result["rv_i"]), 2)  # add + sub

    def test_string_extension(self):
        # Edge case: extension is a bare string, not a list
        mock_data = {"sub": {"extension": "rv_i"}}
        result = process_tier_1(mock_data)
        self.assertIn("rv_i", result)
        self.assertIn("sub", result["rv_i"])

    def test_missing_extension_key(self):
        # Edge case: instruction has no 'extension' field at all
        mock_data = {"nop": {}}
        result = process_tier_1(mock_data)
        # Should produce an empty map, not crash
        self.assertEqual(len(result), 0)

    def test_multi_extension_instruction(self):
        # Instruction in 3 extensions should appear in all 3
        mock_data = {
            "aes64ds": {"extension": ["rv64_zknd", "rv64_zkn", "rv64_zk"]}
        }
        result = process_tier_1(mock_data)
        self.assertIn("aes64ds", result["rv64_zknd"])
        self.assertIn("aes64ds", result["rv64_zkn"])
        self.assertIn("aes64ds", result["rv64_zk"])

    def test_returns_defaultdict(self):
        mock_data = {"add": {"extension": ["rv_i"]}}
        result = process_tier_1(mock_data)
        self.assertIsInstance(result, defaultdict)


if __name__ == "__main__":
    unittest.main()