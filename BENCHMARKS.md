# Measurements and comparison protocol

## Qwen4 exploratory result

Basalt 0.8.0, Qwen4-35B-A3B NVFP4, RTX 5090 at 425 W, DFlash 2, spec 8, INT8 KV, 262,144 context, one slot, PLE in RAM. All experts were GPU resident. The isolated candidate pack contained the same draft payload produced by `--block Cyrillic`. This comparison used a modified pack. It did not benchmark the code in upstream PR #2177.

| Output language | Baseline decode | Expanded decode | Mean accepted draft share |
| --- | ---: | ---: | ---: |
| Russian | 363.1 tok/s | 407.9 tok/s | 29.2% → 35.7% |
| English | 515.1 tok/s | 511.6 tok/s | 54.8% → 54.8% |

Six prompts per language, one run per condition after warm-up, 320 generated tokens each, temperature 0 and reasoning off. The twelve pairs of generated texts matched byte for byte. Active base rows went from 40,282 to 58,720. The result is a single A/B observation on short prompts. It does not establish a general speedup or a quality improvement.

## Reproduce responsibly

1. Record the engine commit, pack hash, list hash, GPU power limit, expert placement, slot count, context, KV type, speculative window and sampling settings. Only vary the list. Use original weights for both runs.
2. Keep the samples used for ranking separate from test prompts. Include English controls, mixed-language requests, prose, code and structured tasks. Use a fresh session per request.
3. Run a fixed warm-up, then compare A (original), B (candidate), B, A with identical prompt order. Repeat the block to estimate noise. Avoid competing GPU jobs and monitor power and temperature.
4. Save the active row count, prompt length, reused prefix, time to first token, output tokens, decode time, draft acceptance, memory and a hash of each greedy reply. Check any mismatch before deployment.
5. Calculate throughput as total output tokens divided by total decode time. Report each language separately, including regressions. Larger inputs, sampling and other drafters can behave differently.

The [prompt pairs](prompts.json) are synthetic. Request exactly 320 output tokens at most and check actual completion lengths. Avoid publishing your own private prompts or responses.
