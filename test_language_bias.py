"""Exercise the CLI against a small pack with real byte BPE and no weights."""
import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

from model_file import ModelFile, ModelWriter
from tokenizer import BYTE_TO_UNICODE
import qwen_draft_vocab as draft
from language_bias import SCRIPTS


class LanguageBias(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.pack = self.root / "fixture.basalt"
        words = [" дом", " they", " return", " cheval", " fenêtre", "東京", "ほん",
                 "カナ", "한글", "ภาษา", "سلام", "γειά", "שלום", "काम", "abcЯ",
                 "MINT-6093", "123", " !", "special", "hidden", "дом,", "ab"]
        self.ids = {w: 256 + i for i, w in enumerate(words)}
        tokens = [BYTE_TO_UNICODE[b] for b in range(256)]
        tokens += ["".join(BYTE_TO_UNICODE[b] for b in w.encode()) for w in words]
        tokens += [f"<pad{i}>" for i in range(1500)]
        types = [1] * (256 + len(words)) + [3] * 1500
        types[self.ids["hidden"]] = 3
        cfg = dict(model="gpt2", pre="qwen35", vocab_size=len(tokens),
                   special_ids={"special": self.ids["special"]})
        writer = ModelWriter(str(self.pack))
        for name, value in [("tokenizer", cfg), ("token_type", types),
                            ("vocab", {w: i for i, w in enumerate(tokens)})]:
            writer.add_bytes("tokenizer/" + name + ".json", json.dumps(value).encode())
        writer.add_bytes("tokenizer/merges.txt", b"a b")
        writer.add_bytes("mtp/draft_vocab", struct.pack("<ii", 0, 1))
        writer.close()

    def generate(self, *args):
        with patch.object(sys, "argv", ["gen", str(self.pack), *args]), patch("sys.stdout", io.StringIO()):
            draft.main()

    def weights(self, file):
        return json.loads(file.read_text())["logit_bias"]

    def test_batch(self):
        out = self.root / "all"
        self.generate(str(out), "--language", "all", "--profile", "both")
        self.assertEqual(len(list(out.iterdir())), 33)
        target = dict(zip("ru ar el he hi th ko ja zh fr en".split(),
                          [" дом", "سلام", "γειά", "שלום", "काम", "ภาษา", "한글",
                           "ほん", "東京", " fenêtre", " they"]))
        self.assertEqual(target.keys(), SCRIPTS.keys())
        for lang, word in target.items():
            raw = (out / (lang + ".bin")).read_bytes()
            self.assertIn(self.ids[word], [i for i, in struct.iter_unpack("<i", raw)])
            d = self.weights(out / (lang + ".bias.json"))
            c = self.weights(out / (lang + ".coding.bias.json"))
            for weights in (c, d):
                if lang != "en":
                    self.assertNotIn(str(self.ids[word]), weights)
                for token in ("MINT-6093", "123", " !", "special", "hidden", "abcЯ", "дом,"):
                    self.assertNotIn(str(self.ids[token]), weights)
                self.assertNotIn("128", weights)  # partial UTF-8 byte
                self.assertEqual(weights.get(str(self.ids["東京"])), None if lang in ("zh","ja","ko") else -3)
                self.assertEqual(weights.get(str(self.ids[" дом"])), None if lang == "ru" else -0.45)
            self.assertEqual(d[str(self.ids[" they"])], -0.10)
            self.assertEqual(c[str(self.ids[" they"])], -0.30)
            self.assertNotIn(str(self.ids[" return"]), c)
            self.assertEqual(d.get(str(self.ids[" cheval"])), None if lang == "fr" else -0.10)

    def test_default_and_legacy(self):
        out = self.root / "ru.bin"
        self.generate(str(out), "--language", "ru")
        self.assertEqual(self.weights(out.with_suffix(".bias.json"))[str(self.ids[" return"])], -0.1)
        old = self.root / "legacy.bin"
        self.generate(str(old), "--script", "Cyrillic")
        self.assertEqual(old.read_bytes(), out.read_bytes())
        self.assertFalse(old.with_suffix(".bias.json").exists())

    def test_pack_copy_and_exclusive_output(self):
        path = self.root / "new.basalt"
        self.generate(str(path), "--language", "ru", "--profile", "C", "--pack-copy")
        self.assertNotIn(str(self.ids[" return"]), self.weights(path.with_suffix(".coding.bias.json")))
        self.assertNotEqual(ModelFile(str(path)).read("mtp/draft_vocab"), ModelFile(str(self.pack)).read("mtp/draft_vocab"))
        with self.assertRaises(FileExistsError):
            self.generate(str(path), "--language", "ru", "--pack-copy")
        self.assertFalse(path.with_suffix(".bias.json").exists())
        with self.assertRaises(FileExistsError):
            self.generate(str(self.root / "new.bin"), "--language", "ru", "--profile", "both")
        self.assertFalse((self.root / "new.bin").exists())
        self.assertFalse(path.with_suffix(".bias.json").exists())
