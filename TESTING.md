# Test a language on your own machine

[Back to downloads](README.md) · [Measured results](BENCHMARKS.md)

Download the [repository ZIP](https://github.com/AiGonzoDev/llm-language-packs/archive/refs/heads/main.zip) and open a terminal in the extracted folder. The test scripts use Python 3.11+ with no dependencies. They send synthetic prompts to your local Basalt API and save timing, token counts and SHA-256 hashes. They do not save answers.

## Two runs and a comparison

Start Basalt with the **original model**. Replace `MODEL` with its API alias, as listed by `/v1/models`. Run this in another terminal.

```sh
python3 benchmark.py run MODEL ru before.jsonl
```

Restart Basalt with the [matching preset](README.md). Check the startup log for the new base row count. Use the new alias if it changed.

```sh
python3 benchmark.py run MODEL ru after.jsonl
python3 benchmark.py compare before.jsonl after.jsonl
```

Replace `ru` with `ar`, `el`, `he`, `hi`, `th`, `ko`, `ja`, `zh` or `en`. Use `--url http://127.0.0.1:8080` to change the server address. The runner assumes a local endpoint without authentication. Keep the port private.

- Each [language](suite.json) has a story, a retail report, a technical explanation and a JSON itinerary. Each request gets a new session, temperature 0, reasoning off and up to 192 output tokens. Use `--tokens 512` on both runs for longer answers. A length cap can truncate JSON. This is a timing test.
- Use `original` instead of a language code for the [original six Russian/English pairs](prompts.json), capped at 320 tokens each. Use `all` for all 40 newer tasks.
- The script sends two warm-ups first. Use fresh output filenames. Keep all other settings identical. For a stronger comparison run A, B, B, A and repeat. Avoid changing expert placement during a comparison.
- **Request tok/s** includes prompt processing and API overhead. It is total generated tokens divided by total elapsed request time. **Identical** counts exact UTF-8 reply matches. If hashes differ, repeat the original model and check expert placement. A speed change alone says nothing about answer quality.

## Match the decode figures

Use a fresh dedicated server log per run with exactly two warm-ups and no other traffic. Save the Basalt router output containing `s1 done` and `tg=` alongside the request records, for example `before.log` and `after.log`. Then run

```sh
python3 decode.py before.jsonl after.jsonl > results.csv
```

The parser checks request and completion counts. It reports engine decode speed and draft acceptance. Divide total tokens by the sum of `tokens / decode_tok_s` for each condition. Keep different languages separate. Compare the same style, language, prompt hash and token cap. Both the order and the hashes matter.

For a reproducible report include the exact model and list hashes, engine version, device, power limit, expert placement, KV settings, speculative window and number of repeats. Share synthetic prompt IDs and timings only after checking for local identifiers.

## Recalculate the published tables

Run `python3 report.py multilingual.csv` in the repository. To collect an equivalent file, use `all` for the first and last baseline per model, and the matching language code once for each preset in suite order. Use filenames such as `qwen4-A1.jsonl`, `qwen4-ru.jsonl`, `qwen4-A2.jsonl` and the same pattern with `flash-`. Keep the model alias unchanged. Merge all 22 runs with `decode.py` and supply the resulting CSV path to `report.py`. Use a separate output directory to keep the published records intact.
