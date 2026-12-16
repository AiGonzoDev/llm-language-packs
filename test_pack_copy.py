import tempfile
import unittest
from pathlib import Path

from model_file import ModelFile, ModelWriter
from pack_copy import write_copy


class CopyPack(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp) / "old.basalt", Path(tmp) / "new.basalt"
            writer = ModelWriter(str(src))
            writer.add_bytes("mtp/draft_vocab", bytes(4))
            writer.add_bytes("weights", b"fixture")
            writer.close()
            original = src.read_bytes()
            model = ModelFile(str(src))
            payload = bytes(4) + (1).to_bytes(4, "little")
            write_copy(model, dst, payload)
            result = ModelFile(str(dst))
            self.assertEqual(result.read("mtp/draft_vocab"), payload)
            self.assertEqual(result.read("weights"), b"fixture")
            self.assertEqual(src.read_bytes(), original)
            with self.assertRaises(FileExistsError):
                write_copy(model, dst, payload)
            with self.assertRaises(FileExistsError):
                write_copy(model, src, payload)
            with src.open("r+b") as f:
                f.seek(model.section("weights")[0])
                f.write(b"x")
            with self.assertRaises(ValueError):
                write_copy(model, Path(tmp) / "bad.basalt", payload)
            self.assertFalse((Path(tmp) / "bad.basalt").exists())
