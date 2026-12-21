import hashlib
import io
import json
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

import apply_preset as tool
import benchmark
import decode

HERE = Path(__file__).resolve().parent


class Presets(unittest.TestCase):
    def test_mixed(self):
        def read(name):
            raw = (HERE / "presets" / name).read_bytes()
            cut = tool.PRESETS[name][1] * 4
            ids = [v for v, in struct.iter_unpack("<i", raw)]
            return set(ids[:cut//4]), set(ids[cut//4:]), hashlib.sha256(raw[:cut]).hexdigest()
        base, tail, _ = read("qwen4-cyrillic.bin")
        mixed, remaining, digest = read("qwen4-ru-en-code.bin")
        self.assertEqual(digest, "054b152c7b359525ce70b65cefc50a9fca1af9a018d5fe895fc7612f01add9b5")
        self.assertTrue(base <= mixed)
        self.assertEqual(remaining, tail - mixed)

    def test_inventory(self):
        names = {p.name for p in (HERE / "presets").glob("*.bin")}
        self.assertEqual(names, set(tool.PRESETS))
        for name, (digest, rows) in tool.PRESETS.items():
            data = (HERE / "presets" / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
            ids = [v for v, in struct.iter_unpack("<i", data)]
            self.assertEqual(len(set(ids)), len(ids))
            self.assertGreaterEqual(min(ids), 0)
            self.assertLess(max(ids), 248320)
            self.assertLessEqual(len(ids), 247296)
            self.assertEqual([i for i in range(1, len(ids)) if ids[i] < ids[i-1]], [rows])

    def test_copy_and_reject(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "old.basalt"
            header = bytearray(65536)
            struct.pack_into("<IQ", header, 12, 1, len(header) + 600000)
            struct.pack_into("<64sQQ", header, 64, b"mtp/draft_vocab", len(header), 4)
            data = header + bytes(599996) + b"tail"
            src.write_bytes(data)
            preset = HERE / "presets/qwen4-cyrillic.bin"
            with self.assertRaises(ValueError):
                tool.apply(src, preset)
            with patch.dict(tool.PACKS, {hashlib.sha256(header).hexdigest():
                                        ("qwen4", hashlib.sha256(data).hexdigest())}):
                with self.assertRaises(ValueError):
                    tool.apply(src, HERE / "presets/flash-cyrillic.bin")
                tool.apply(src, preset)
                out = (src.parent / "old-cyrillic.basalt").read_bytes()
                self.assertEqual(out[65536:65536+preset.stat().st_size], preset.read_bytes())
                self.assertEqual(out[-4:], b"tail")
                self.assertEqual(src.read_bytes(), data)
                with self.assertRaises(FileExistsError):
                    tool.apply(src, preset)

    def test_stream_boundary(self):
        data = bytes(8388612)
        out = io.BytesIO()
        tool.stream(io.BytesIO(data), out, [(8388606, b"abcdef")], hashlib.sha256(data).hexdigest())
        self.assertEqual(out.getvalue()[-6:], b"abcdef")

    def test_suite(self):
        self.assertEqual(len(list(benchmark.cases("all"))), 40)
        self.assertEqual(len(list(benchmark.cases("original"))), 12)
        for code, (script, *_) in json.loads((HERE / "suite.json").read_text(encoding="utf8")).items():
            if code != "en":
                for short in ("qwen4", "flash"):
                    self.assertIn(f"{short}-{script}.bin", tool.PRESETS)

    def test_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.jsonl"
            path.write_text('{"tokens": 192}')
            log = path.with_suffix(".log")
            line = "[server] s1 done  pp=10/0c 0.1s  tg=192 123.4t/s acc=40%\n"
            log.write_text(line * 3)
            self.assertEqual(decode.combine(path, log)[0]["decode_tok_s"], 123.4)
            log.write_text(line * 4)
            with self.assertRaises(ValueError):
                decode.combine(path, log)
