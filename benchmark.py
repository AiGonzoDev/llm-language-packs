"""Run matched Basalt requests. No dependencies or saved response text."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import urllib.request
import uuid

HERE = Path(__file__).resolve().parent
STYLES = ("story", "report", "tutorial", "json")


def cases(lang):
    if lang == "original":
        for i, pair in enumerate(json.loads((HERE / "prompts.json").read_text(encoding="utf8"))):
            for j in (i % 2, 1 - i % 2):
                yield ("ru", "en")[j], str(i), pair[j]
        return
    suite = json.loads((HERE / "suite.json").read_text(encoding="utf8"))
    for code in suite if lang == "all" else [lang]:
        _, instruction, *tasks = suite[code]
        for style, task in zip(STYLES, tasks, strict=True):
            yield code, style, instruction + " " + task


def ask(args, prompt, limit):
    body = dict(model=args.model, temperature=0, reasoning_effort="none",
                max_tokens=limit, session_id=uuid.uuid4().hex,
                messages=[dict(role="user", content=prompt)])
    req = urllib.request.Request(args.url.rstrip("/") + "/v1/chat/completions",
                                 json.dumps(body).encode(), {"Content-Type": "application/json"})
    start = time.monotonic()
    with urllib.request.urlopen(req, timeout=300) as response:
        result = json.load(response)
    seconds = time.monotonic() - start
    answer = result["choices"][0]["message"]["content"]
    tokens = result["usage"]["completion_tokens"]
    if not answer or tokens <= 0:
        raise ValueError("Empty completion")
    return dict(tokens=tokens, seconds=seconds, sha256=hashlib.sha256(answer.encode()).hexdigest(),
                finish=result["choices"][0].get("finish_reason"))


def read(path):
    rows = [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]
    return {(r["lang"], r["style"]): r for r in rows}


def compare(a, b):
    left, right = read(a), read(b)
    if not right or not right.keys() <= left.keys():
        raise ValueError("Missing baseline prompts")
    for lang in sorted({k[0] for k in right}):
        keys = [k for k in right if k[0] == lang]
        for k in keys:
            for field in ("prompt_sha256", "limit"):
                if left[k][field] != right[k][field]:
                    raise ValueError(f"{field} differs for {k}")
        def rate(rows):
            return sum(rows[k]["tokens"] for k in keys) / sum(rows[k]["seconds"] for k in keys)
        x, y = rate(left), rate(right)
        same = sum(left[k]["sha256"] == right[k]["sha256"] for k in keys)
        print(f"{lang} request tok/s {x:.1f} -> {y:.1f} ({y/x-1:+.1%}), identical {same}/{len(keys)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    run = commands.add_parser("run")
    run.add_argument("model", help="model alias served by Basalt")
    run.add_argument("language", help="language code, all, or original for the Russian/English study")
    run.add_argument("output", type=Path)
    run.add_argument("--url", default="http://127.0.0.1:8080")
    run.add_argument("--tokens", type=int)
    diff = commands.add_parser("compare")
    diff.add_argument("baseline", type=Path)
    diff.add_argument("candidate", type=Path)
    args = parser.parse_args()
    if args.action == "compare":
        return compare(args.baseline, args.candidate)
    limit = args.tokens or (320 if args.language == "original" else 192)
    tasks = list(cases(args.language))
    with args.output.open("x", encoding="utf8") as f:
        ask(args, "Reply only with OK", 16)
        ask(args, "Describe the seasons in detail.", 64)
        for lang, style, prompt in tasks:
            row = ask(args, prompt, limit)
            row.update(model=args.model, lang=lang, style=style, limit=limit,
                       prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest())
            print(json.dumps(row), file=f, flush=True)
            print(lang, style, row["tokens"], f'{row["seconds"]:.3f}s', flush=True)
            time.sleep(0.4)


if __name__ == "__main__":
    main()
