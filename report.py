"""Recompute the multilingual comparison from decode.py CSV records."""
import csv
from pathlib import Path
import sys


def rate(rows, request=False):
    seconds = sum(float(r["seconds"]) if request else int(r["tokens"]) / float(r["decode_tok_s"])
                  for r in rows)
    return sum(int(r["tokens"]) for r in rows) / seconds


def report(rows, model):
    print(f"## {model}")
    print()
    print("| Language | Original tok/s | Preset tok/s | Decode gain | Request gain | Same replies |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    groups = {}
    for r in rows:
        if not r["run"].startswith(model + "-"):
            continue
        key = (r["run"], r["lang"], r["style"])
        if key in groups:
            raise ValueError(f"Duplicate row {key}")
        groups[key] = r
    for code in ("ru", "ar", "el", "he", "hi", "th", "ko", "ja", "zh"):
        baseline, candidate, same = [], [], 0
        for style in ("story", "report", "tutorial", "json"):
            a, b, c = [groups[model + "-" + tag, code, style] for tag in ("A1", code, "A2")]
            for field in ("prompt_sha256", "limit", "model"):
                if not a[field] == b[field] == c[field]:
                    raise ValueError(f"Different {field} in {code}/{style}")
            same += int(a["sha256"] == b["sha256"] == c["sha256"])
            baseline.extend([a, c])
            candidate.append(b)
        x, y = rate(baseline), rate(candidate)
        gain = rate(candidate, True) / rate(baseline, True) - 1
        print(f"| {code} | {x:.1f} | {y:.1f} | {y/x-1:+.1%} | {gain:+.1%} | {same}/4 |")
    print()


if __name__ == "__main__":
    with Path(sys.argv[1] if len(sys.argv) > 1 else "multilingual.csv").open(encoding="utf8") as f:
        data = list(csv.DictReader(f))
    for model in ("qwen4", "flash"):
        report(data, model)
