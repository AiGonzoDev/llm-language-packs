"""Host-only checks for the Qwen draft list generator."""
from collections import Counter
import struct
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qwen_draft_vocab as draft  # noqa: E402
from tokenizer import BYTE_TO_UNICODE  # noqa: E402


def pack(*ids):
    return struct.pack(f"<{len(ids)}i", *ids)


def spelling(text):
    return "".join(BYTE_TO_UNICODE[b] for b in text.encode())


class DraftList(unittest.TestCase):
    def test_multiple_scripts_and_partial_utf8(self):
        vocab = {spelling(t): i for i, t in enumerate(("cat", "дом", "β", "ا", "東京"))}
        vocab[BYTE_TO_UNICODE[0x80] + spelling("я")] = 5
        self.assertEqual(draft.select(vocab, draft.matcher(["Greek", "Arabic"], ["Cyrillic"])), {1, 2, 3, 5})
        self.assertEqual(draft.select(vocab, draft.matcher(["Han"], [])), {4})

    def test_promote_and_preserve_second_tier(self):
        raw = pack(0, 4, 8, 1, 3, 7)
        data, before, after = draft.expand(raw, 2048, {3, 5, 8}, Counter(), None)
        self.assertEqual((before, after), (3, 5))
        self.assertEqual(data, pack(0, 3, 4, 5, 8, 1, 7))
        self.assertEqual(draft.expand(data, 2048, {3, 5, 8}, Counter(), None)[0], data)

    def test_sample_budget_excludes_selected_and_breaks_ties_by_id(self):
        counts = Counter({1: 9, 3: 7, 5: 3, 4: 3})
        self.assertEqual(draft.expand(pack(1), 2048, {3}, counts, 1)[0], pack(1, 3, 4))

    def test_frequency_weighted_coverage(self):
        counts = Counter({2: 90, 8: 10})
        self.assertEqual(draft.coverage(counts, pack(1, 2, 8), 2), 0.9)

    def test_context_capacity(self):
        with self.assertRaises(ValueError):
            draft.expand(pack(0, 1), 1025, set(), Counter(), None)

    def test_reject_invalid(self):
        for raw in (b"", b"x", pack(1, 1), pack(-1), pack(12), pack(3, 2, 1)):
            with self.assertRaises(ValueError):
                draft.expand(raw, 12, set(), Counter(), None)
        with self.assertRaises(ValueError):
            draft.matcher(["Greek}.*"], [])


if __name__ == "__main__":
    unittest.main()
