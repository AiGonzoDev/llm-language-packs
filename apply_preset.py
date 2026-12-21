"""Apply a verified draft list to a NEW copy of either supported Basalt v2 pack."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import struct
import sys
import tempfile

# Match the entire 64 KiB header first, then verify every source byte during copying.
PACKS = {
    "d358d5dce3ec06b2e8a31c88697094c5d8191ddf4d342b09ee5784f567e291a2":
        ("qwen4", "82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371"),
    "5292c55700353ae33bd3f4597a6568d41e5bfba86b0aee5b839a6b63186695a0":
        ("flash", "d1da7a31204ed3fcc06e7b8f9133bad7fc9b24369053e4484b8392f2be467839"),
}
PRESETS = {
    "qwen4-ru-en-code.bin": ("dd38edb3dc0d65feb61509e1754b40bf123ec576d1445352399e81d9966dca39", 69737),
    "flash-arabic.bin": ("9d40235edca2210fee180c17438b7bf3ce2be37ef6b727edea70cfdab6f8a8c3", 49278),
    "flash-cyrillic.bin": ("7c20194638746593f9048e4699f664c169690ba5eb93ba887365132b7ee02058", 58963),
    "flash-devanagari.bin": ("6bb24ebdc5593cd1eae6a9fa89a5a26a560d97d6be348d89bdc16847736e25c5", 41479),
    "flash-greek.bin": ("5ac574c1d428f7400ba81e157809baab0d9f643a83f02681c238877fac2d578d", 42047),
    "flash-han.bin": ("ada7300b33c5b99c7f5039bbcfce8b5d60bec9aff90ad3812004594d552acfb8", 95833),
    "flash-hangul.bin": ("d06ed8ad2961a3a747baa81ec89ffdfc8dda42bddd16994f6fb569ce20950228", 47298),
    "flash-hebrew.bin": ("cd0e7bc4a20b29c5e02877a4d77f20843bc22c04bdd95cf0313e448741042b01", 41043),
    "flash-japanese.bin": ("7884832eca1984a4e3ec4d9595ce54df2acc38f36ca661f1984cbe7135f1e4f0", 99338),
    "flash-thai.bin": ("c28af95e7373b9f3b2a5b6657d8aa7227d40b75823d13f7e5e28d67a5443f5d5", 46248),
    "qwen4-arabic.bin": ("0045069554cf58f23a5060ecb5d07f6775c699e4d4711c3e500093f86e77470d", 49035),
    "qwen4-cyrillic.bin": ("1d135d42c9de50d886f36363be029144a37619323ce90bec7de6da591b8eb44e", 58720),
    "qwen4-devanagari.bin": ("440860c416d6a01b0c00f8556444bfd6e44c836101efa623717793aaa1fb9003", 41236),
    "qwen4-greek.bin": ("969a1b0799da1a74e6c6e07ddd8f9c9f12e400e53d4ea8a0b256b769801bc175", 41804),
    "qwen4-han.bin": ("db7796306cf36232a0f4b7fbf16495ecee7d52b612f4e5b68634bd44b5410640", 95590),
    "qwen4-hangul.bin": ("deca7140952d7bb4833e9bfff075bbd744e9812dc700aad54af7e6c6d33fc847", 47055),
    "qwen4-hebrew.bin": ("700edca0dd93b7230e9ad3767a5a175e21f94a97341174e0a3010d61906a35ac", 40800),
    "qwen4-japanese.bin": ("8ed6c586b448466b1fd54a8edd3b5320c30072e85c1007f66379d51208ff2e30", 99095),
    "qwen4-thai.bin": ("1fab384719e69bbefacb0028ea55f77740caa20eecf2b7a1ad1d94a8ec3216d0", 46005),
}


def prepare(source, preset):
    header = bytearray(source.read(65536))
    info = PACKS.get(hashlib.sha256(header).hexdigest())
    if not info or os.fstat(source.fileno()).st_size != struct.unpack_from("<Q", header, 16)[0]:
        raise ValueError("Unknown pack. Use the original supported pack or generate a custom list.")
    model, digest = info
    if preset.name not in PRESETS or not preset.name.startswith(model + "-"):
        raise ValueError(f"Choose a {model}-*.bin download and keep its filename.")
    expected, rows = PRESETS[preset.name]
    with preset.open("rb") as f:
        data = f.read(1024 * 1024)
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("Preset checksum failed. Download the raw .bin file again.")
    # In the two known single-file v2 packs, this section has 2 MiB reserved.
    for pos in range(64, 64 + 128 * struct.unpack_from("<I", header, 12)[0], 128):
        name, offset, old_size = struct.unpack_from("<64sQQ", header, pos)
        if name.rstrip(b"\0") == b"mtp/draft_vocab":
            break
    else:
        raise ValueError("Missing draft list")
    source.seek(offset + old_size)
    if len(data) < old_size or any(source.read(len(data) - old_size)):
        raise ValueError("Unexpected draft section padding")
    struct.pack_into("<Q32s", header, pos + 72, len(data), bytes.fromhex(expected))
    print(f"{model} / {preset.stem.split('-', 1)[1]} / {rows:,} base rows", flush=True)
    return digest, [(0, header), (offset, data)]


def stream(source, dest, changes, digest):
    source.seek(0)
    original, candidate = hashlib.sha256(), hashlib.sha256()
    start = 0
    while chunk := source.read(8 * 1024 * 1024):
        original.update(chunk)
        end = start + len(chunk)
        for offset, payload in changes:
            lo, hi = max(start, offset), min(end, offset + len(payload))
            if lo < hi:
                chunk = chunk[:lo-start] + payload[lo-offset:hi-offset] + chunk[hi-start:]
        dest.write(chunk)
        candidate.update(chunk)
        start = end
    if original.hexdigest() != digest:
        raise ValueError("Source pack checksum failed")
    return candidate.digest()


def apply(pack, preset, check=False):
    with pack.open("rb") as source:
        digest, changes = prepare(source, preset)
        if check:
            return
        output = pack.with_name(pack.stem + "-" + preset.stem.split("-", 1)[1] + ".basalt")
        if output.exists():
            raise FileExistsError(output)
        if shutil.disk_usage(pack.parent).free <= pack.stat().st_size:
            raise ValueError("Need free space for a second pack")
        with tempfile.TemporaryDirectory(dir=pack.parent) as tmp:
            path = Path(tmp) / "candidate"
            print("Copying and checking the original…", flush=True)
            with path.open("xb") as dest:
                expected = stream(source, dest, changes, digest)
                dest.flush()
                os.fsync(dest.fileno())
            print("Verifying the new pack…", flush=True)
            with path.open("rb") as f:
                if hashlib.file_digest(f, "sha256").digest() != expected:
                    raise ValueError("Output checksum failed")
            # Windows rename fails if the destination exists. POSIX rename can overwrite it.
            if os.name == "nt":
                os.rename(path, output)
            else:
                os.link(path, output)
        print(f'Ready. Run: basalt serve "{output}" --spec 8')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack", type=Path)
    parser.add_argument("preset", type=Path)
    parser.add_argument("--check", action="store_true", help="check header and preset only, without copying")
    args = parser.parse_args()
    try:
        if sys.version_info < (3, 11):
            raise ValueError("Use Python 3.11 or newer")
        apply(args.pack, args.preset, args.check)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
