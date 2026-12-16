"""Expand a Qwen4 or Flash-Next draft list from Unicode scripts, blocks or UTF-8 sample text."""
import argparse
from collections import Counter
import json
from pathlib import Path
import struct
import sys

import regex

from model_file import ModelFile
from tokenizer import Tokenizer, UNICODE_TO_BYTE


def matcher(scripts, blocks):
    patterns = []
    for prop, names in (("Script", scripts), ("Block", blocks)):
        for name in names:
            if not regex.fullmatch("[a-zA-Z0-9_ -]+", name):
                raise ValueError(f"invalid {prop} name: {name!r}")
            patterns.append(r"\p{" + prop + "=" + name + "}")
    return regex.compile("|".join(patterns)) if patterns else None


def select(vocab, pattern):
    if pattern is None:
        return set()
    selected = set()
    for token, index in vocab.items():
        # A BPE token can start or end inside a UTF-8 character.
        raw = bytes(UNICODE_TO_BYTE[c] for c in token)
        if pattern.search(raw.decode("utf-8", errors="ignore")):
            selected.add(index)
    return selected


def expand(packed, n_vocab, selected, counts, limit):
    if not packed or len(packed) % 4:
        raise ValueError("invalid mtp/draft_vocab length")
    ids = [row[0] for row in struct.iter_unpack("<i", packed)]
    if len(set(ids)) != len(ids) or min(ids) < 0 or max(ids) >= n_vocab:
        raise ValueError("duplicate or unknown draft ID")
    cuts = [i for i in range(1, len(ids)) if ids[i] < ids[i - 1]]
    if len(cuts) > 1:
        raise ValueError("expected at most two ascending draft tiers")
    cut = cuts[0] if cuts else len(ids)
    base = set(ids[:cut]) | selected
    ranked = sorted(counts.keys() - base, key=lambda i: (-counts[i], i))
    base.update(ranked[:limit])
    if not base or min(base) < 0 or max(base) >= n_vocab:
        raise ValueError("selection outside tokenizer vocabulary")
    # Keep the second tier in order. Remove rows promoted into the base.
    result = sorted(base) + [i for i in ids[cut:] if i not in base]
    if len(result) + 1024 > n_vocab:
        raise ValueError("leave at least 1024 context rows free; use fewer scripts or a smaller --top")
    return struct.pack(f"<{len(result)}i", *result), cut, len(base)


def frequencies(tokenizer, paths):
    counts = Counter()
    for path in paths:
        with path.open(encoding="utf-8-sig") as f:
            for line in f:
                counts.update(tokenizer.encode(line))
    if paths and not counts:
        raise ValueError("empty text input")
    return counts


def coverage(counts, packed, size):
    base = set(struct.unpack_from(f"<{size}i", packed))
    return sum(count for i, count in counts.items() if i in base) / counts.total()


def build(model, pattern, samples, limit, evaluation):
    def read(name):
        if name not in model.names() or not model.verify(name):
            raise ValueError(f"missing or corrupt {name}")
        return model.read(name)

    cfg = json.loads(read("tokenizer/tokenizer.json"))
    if cfg["model"] != "gpt2" or cfg["pre"] not in ("qwen4", "qwen35"):
        raise ValueError("expected a Qwen4 or Flash-Next byte-level BPE tokenizer")
    vocab = json.loads(read("tokenizer/vocab.json"))
    if len(vocab) != cfg["vocab_size"] or set(vocab.values()) != set(range(len(vocab))):
        raise ValueError("token IDs do not match the tokenizer")
    counts = Counter()
    if samples or evaluation:
        if any(a.samefile(b) for a in samples for b in evaluation):
            raise ValueError("use different files for selection and evaluation")
        tokens = sorted(vocab, key=vocab.get)
        merges = read("tokenizer/merges.txt").decode().splitlines()
        types = json.loads(read("tokenizer/token_type.json"))
        tokenizer = Tokenizer(tokens, merges, types, cfg["pre"], cfg.get("special_ids"))
        counts = frequencies(tokenizer, samples)
    embedded = read("mtp/draft_vocab")
    data, before, after = expand(embedded, len(vocab), select(vocab, pattern), counts, limit)
    if evaluation:
        held = frequencies(tokenizer, evaluation)
        print(f"Static coverage on {held.total()} held-out tokens: "
              f"{coverage(held, embedded, before):.2%} -> {coverage(held, data, after):.2%}")
    return data, before, after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack")
    parser.add_argument("output", type=Path)
    parser.add_argument("--pack-copy", action="store_true", help="write a full new single-file pack instead of raw IDs")
    parser.add_argument("--script", action="append", default=[], help="Unicode Script name, e.g. Greek (repeatable)")
    parser.add_argument("--block", action="append", default=[], help="Unicode Block name, e.g. Cyrillic (repeatable)")
    parser.add_argument("--sample", type=Path, action="append", default=[], help="UTF-8 text file (repeatable)")
    parser.add_argument("--top", type=int, help="cap additional sample IDs by frequency, after script and block selection")
    parser.add_argument("--eval", type=Path, action="append", default=[], help="separate UTF-8 evaluation text (repeatable)")
    args = parser.parse_args()
    if not (args.script or args.block or args.sample):
        parser.error("choose --script, --block or --sample")
    if args.top is not None and (args.top < 1 or not args.sample):
        parser.error("--top requires --sample and a positive count")
    model = ModelFile(args.pack)
    data, before, after = build(model, matcher(args.script, args.block), args.sample, args.top, args.eval)
    if args.pack_copy:
        from pack_copy import write_copy
        write_copy(model, args.output, data)
    else:
        if args.output.suffix.lower() == ".basalt":
            parser.error("use --pack-copy for a .basalt output or choose a .bin filename")
        with args.output.open("xb") as f:
            f.write(data)
    print(f"{before} -> {after} base rows, {len(data) // 4} total")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, regex.error) as exc:
        sys.exit(f"draft vocabulary: {exc}")
