"""Join a fresh Basalt server log to benchmark.py request records."""
import argparse
import csv
import json
from pathlib import Path
import re
import sys


def combine(path, log):
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    lines = [line for line in log.read_text(encoding="utf8", errors="replace").splitlines()
             if re.search(r"\bs\d+ done\s+pp=", line)]
    if not rows or len(lines) != len(rows) + 2:
        raise ValueError(f"{path}: use a dedicated server log with exactly two warm-ups")
    for row, line in zip(rows, lines[2:], strict=True):
        match = re.search(r"tg=(\d+) ([\d.]+)t/s", line)
        if not match or int(match[1]) != row["tokens"]:
            raise ValueError(f"{path}: engine and client token counts differ")
        acceptance = re.search(r"acc=(\d+)%", line)
        row["decode_tok_s"] = float(match[2])
        row["accept_percent"] = int(acceptance[1]) if acceptance else ""
        row["run"] = path.stem
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="each .jsonl needs a matching .log")
    args = parser.parse_args()
    writer = None
    for path in args.files:
        rows = combine(path, path.with_suffix(".log"))
        if writer is None:
            writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
