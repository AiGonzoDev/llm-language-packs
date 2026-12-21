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


def load_inputs(model, samples, evaluation, need_bias=False):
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
    tokenizer = None
    if samples or evaluation or need_bias:
        if any(a.samefile(b) for a in samples for b in evaluation):
            raise ValueError("use different files for selection and evaluation")
        tokens = sorted(vocab, key=vocab.get)
        merges = read("tokenizer/merges.txt").decode().splitlines()
        types = json.loads(read("tokenizer/token_type.json"))
        tokenizer = Tokenizer(tokens, merges, types, cfg["pre"], cfg.get("special_ids"))
        counts = frequencies(tokenizer, samples)
    embedded = read("mtp/draft_vocab")
    held = frequencies(tokenizer, evaluation)
    return vocab, embedded, counts, held, tokenizer


def make_vocab(inputs, pattern, limit, extra=()):
    vocab, embedded, counts, held, _ = inputs
    selected = select(vocab, pattern)
    selected.update(extra)
    data, before, after = expand(embedded, len(vocab), selected, counts, limit)
    if held:
        print(f"Static coverage on {held.total()} held-out tokens: "
              f"{coverage(held, embedded, before):.2%} -> {coverage(held, data, after):.2%}")
    return data, before, after


def build(model, pattern, samples, limit, evaluation):
    return make_vocab(load_inputs(model, samples, evaluation), pattern, limit)


def write_bundle(model, output, pack_copy, data, fields):
    # Exclusive creation also protects existing files in case of concurrent builds.
    created = []
    try:
        for path, payload in fields.items():
            with path.open("x", encoding="utf-8") as f:
                created.append(path)
                json.dump({"logit_bias": payload}, f, separators=(",", ":"), sort_keys=True)
        if pack_copy:
            from pack_copy import write_copy
            write_copy(model, output, data)
        else:
            with output.open("xb") as f:
                created.append(output)
                f.write(data)
    except BaseException:
        for path in created:
            path.unlink(missing_ok=True)
        raise


def generate(args):
    if not args.language:
        model = ModelFile(args.pack)
        data, before, after = build(model, matcher(args.script, args.block), args.sample, args.top, args.eval)
        write_bundle(model, args.output, args.pack_copy, data, {})
        print(f"{before} -> {after} base rows, {len(data) // 4} total")
        return

    from language_bias import BiasIndex, SCRIPTS

    batch = args.language == "all"
    languages = SCRIPTS if batch else (args.language,)
    model = ModelFile(args.pack)
    inputs = load_inputs(model, args.sample, args.eval, need_bias=True)
    profiles = ("general", "coding") if args.profile == "both" else (args.profile or "general",)
    index = BiasIndex(inputs[-1], coding="coding" in profiles)
    if batch:
        args.output.mkdir()
    for lang in languages:
        output = args.output / f"{lang}.bin" if batch else args.output
        scripts = args.script.copy()
        extra = ()
        fields = {}
        if lang == "fr":
            extra = index.french
        elif lang == "en":
            extra = index.english_only
        else:
            scripts.extend(SCRIPTS[lang])
        for profile in profiles:
            suffix = ".coding.bias.json" if profile == "coding" else ".bias.json"
            fields[output.with_suffix(suffix)] = index.weights(lang, profile)
        data, before, after = make_vocab(inputs, matcher(scripts, args.block), args.top, extra)
        write_bundle(model, output, args.pack_copy, data, fields)
        print(f"{output}: {before} -> {after} base rows, {len(data) // 4} total")
        for path, weights in fields.items():
            print(f"{path}: {len(weights)} biased IDs")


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
    parser.add_argument("--language", metavar="CODE",
                        help="build draft IDs and logit_bias together; all requires a new output directory")
    parser.add_argument("--profile", choices=["general", "coding", "both", "D", "C"],
                        help="general (D, default), coding (C), or both bias files")
    args = parser.parse_args()
    args.profile = {"D": "general", "C": "coding"}.get(args.profile, args.profile)
    if not (args.language or args.script or args.block or args.sample):
        parser.error("choose --language, --script, --block or --sample")
    if args.language is not None:
        from language_bias import SCRIPTS
        if args.language not in (*SCRIPTS, "all"):
            parser.error("choose --language from " + ", ".join([*SCRIPTS, "all"]))
    if args.profile and not args.language:
        parser.error("--profile requires --language")
    if args.language == "all" and args.pack_copy:
        parser.error("use one language for --pack-copy")
    if not args.pack_copy and args.output.suffix.lower() == ".basalt":
        parser.error("use --pack-copy for a .basalt output or choose a .bin filename")
    if args.top is not None and (args.top < 1 or not args.sample):
        parser.error("--top requires --sample and a positive count")
    generate(args)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, regex.error) as exc:
        sys.exit(f"draft vocabulary: {exc}")
