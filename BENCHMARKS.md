# Measurements and comparison protocol

## Nine languages and four writing styles

One RTX 5090 at 425 W, 232 measured requests. Each model ran a baseline on [all 40 prompts](suite.json), then one matching preset at a time in the order below, then a second 40-prompt baseline. English was a baseline control only in this suite. All 72 candidate replies matched both original runs byte for byte. Every completion hit the 192-token cap. This measures prefixes, including incomplete JSON, and does not evaluate answer quality.

Each language has four prompts and one candidate run. The two baselines are pooled. Request gain includes prompt processing and API overhead. Small differences may be noise. The earlier Russian study below uses a different set of prompts and a 320-token cap.

Both models ran the same experimental 0.8.0 binary with external lists, spec 8, 262,144 context, 32,768 resident KV tokens, INT8 KV, one slot, temperature zero, reasoning off and fresh sessions. We checked the active base size in every startup log. Qwen4 used GPU-resident experts with PLE in RAM. Flash used fixed placement as described below. An unmodified 0.8.0 engine with copied packs is a separate configuration.

### Qwen4 NVFP4

| Language | Original tok/s | Preset tok/s | Decode gain | Request gain | Same replies |
| --- | ---: | ---: | ---: | ---: | ---: |
| ru | 393.2 | 444.5 | +13.0% | +12.1% | 4/4 |
| ar | 390.2 | 451.6 | +15.7% | +14.5% | 4/4 |
| el | 385.2 | 449.6 | +16.7% | +14.8% | 4/4 |
| he | 343.4 | 389.3 | +13.4% | +12.1% | 4/4 |
| hi | 458.0 | 576.7 | +25.9% | +22.3% | 4/4 |
| th | 362.8 | 408.0 | +12.5% | +11.5% | 4/4 |
| ko | 432.5 | 478.7 | +10.7% | +9.9% | 4/4 |
| ja | 415.4 | 474.2 | +14.2% | +13.2% | 4/4 |
| zh | 435.4 | 530.6 | +21.9% | +19.4% | 4/4 |

### Flash-Next IQ3_S

| Language | Original tok/s | Preset tok/s | Decode gain | Request gain | Same replies |
| --- | ---: | ---: | ---: | ---: | ---: |
| ru | 91.1 | 122.0 | +33.9% | +29.1% | 4/4 |
| ar | 90.3 | 125.5 | +39.0% | +33.3% | 4/4 |
| el | 85.7 | 113.5 | +32.4% | +27.4% | 4/4 |
| he | 85.3 | 110.2 | +29.2% | +22.9% | 4/4 |
| hi | 76.2 | 109.7 | +44.0% | +34.6% | 4/4 |
| th | 85.5 | 104.7 | +22.4% | +19.7% | 4/4 |
| ko | 97.3 | 97.5 | +0.2% | +0.1% | 4/4 |
| ja | 94.6 | 95.6 | +1.0% | +0.8% | 4/4 |
| zh | 97.7 | 99.2 | +1.6% | +1.4% | 4/4 |

### Decode gain by task

| Model | Language | Story | Report | Tutorial | JSON |
| --- | --- | ---: | ---: | ---: | ---: |
| qwen4 | Russian | +6.2% | +22.3% | +16.8% | +8.4% |
| qwen4 | Arabic | +18.9% | +11.6% | +16.0% | +15.7% |
| qwen4 | Greek | +15.4% | +19.3% | +20.2% | +10.7% |
| qwen4 | Hebrew | +16.7% | +11.4% | +14.5% | +9.8% |
| qwen4 | Hindi | +35.1% | +26.3% | +24.3% | +13.3% |
| qwen4 | Thai | +19.3% | +12.8% | +5.2% | +10.5% |
| qwen4 | Korean | +9.1% | +12.5% | +8.6% | +14.7% |
| qwen4 | Japanese | +8.5% | +14.4% | +26.3% | +8.3% |
| qwen4 | Chinese | +27.1% | +18.1% | +18.1% | +23.0% |
| flash | Russian | +27.3% | +41.4% | +49.6% | +19.2% |
| flash | Arabic | +27.6% | +43.1% | +43.0% | +42.7% |
| flash | Greek | +29.7% | +36.5% | +31.6% | +31.4% |
| flash | Hebrew | +24.3% | +25.4% | +45.0% | +24.1% |
| flash | Hindi | +42.5% | +39.3% | +53.3% | +41.9% |
| flash | Thai | +22.2% | +22.0% | +26.1% | +19.7% |
| flash | Korean | +0.0% | +1.7% | +1.4% | -2.4% |
| flash | Japanese | +3.3% | +0.2% | +0.4% | -0.2% |
| flash | Chinese | +3.1% | -0.6% | +1.6% | +2.1% |

Run `python3 report.py multilingual.csv` to recalculate the headline tables from [all 232 records](multilingual.csv). [Run your own comparison](TESTING.md). The original pack SHA-256 values are in [apply_preset.py](apply_preset.py) alongside the preset hashes. The experimental executable had SHA-256 `a51fcb75b7daf4126ccd4a4495f822a62f583195a9d86088e7e383b5ae904aa6`. The prototype binary is not distributed here.

## Qwen4 exploratory result

Basalt 0.8.0, Qwen4-35B-A3B NVFP4, RTX 5090 at 425 W, DFlash 2, spec 8, INT8 KV, 262,144 context, one slot, PLE in RAM. All experts were GPU resident. The isolated candidate pack contained the same draft payload produced by `--block Cyrillic`. This comparison used a modified pack. It did not benchmark the code in upstream PR #2177.

| Output language | Baseline decode | Expanded decode | Mean accepted draft share |
| --- | ---: | ---: | ---: |
| Russian | 363.1 tok/s | 407.9 tok/s | 29.2% → 35.7% |
| English | 515.1 tok/s | 511.6 tok/s | 54.8% → 54.8% |

Six prompts per language, one run per condition after warm-up, 320 generated tokens each, temperature 0 and reasoning off. The twelve pairs of generated texts matched byte for byte. Active base rows went from 40,282 to 58,720. The result is a single A/B observation on short prompts. It does not establish a general speedup or a quality improvement.

## Qwen3.8-Flash-Next IQ3_S

Flash uses MTP. We tested the same generator with a local experimental Basalt 0.8.0 build that loads an external draft list. Both variants used the same executable and unchanged model file. The loader is separate from this repository and from upstream PR #2177. Stock users should check loader support before attempting this experiment.

The original list (A) had 40,525 base rows. Adding `--block Cyrillic` (B) raised that to 58,963. The secondary tier stayed at 65,774. The 498,948-byte candidate list had SHA-256 `7c20194638746593f9048e4699f664c169690ba5eb93ba887365132b7ee02058`.

| Expert placement | Language | A tok/s | B tok/s | Change | Mean accepted draft share |
| --- | --- | ---: | ---: | ---: | ---: |
| Adaptive | Russian | 183.34 | 250.23 | +36.5% | 41.4% → 70.2% |
| Adaptive | English | 244.59 | 246.63 | +0.8% | 67.1% → 65.2% |
| Fixed | Russian | 85.84 | 119.50 | +39.2% | 42.5% → 67.2% |
| Fixed | English | 178.45 | 177.44 | −0.6% | 66.3% → 65.0% |

With adaptive placement, only 3 of 12 baseline replies matched on repeat. Both B runs matched each other on all 12 prompts, but none matched A1. This comparison measures speed on different output sequences. It cannot establish output equivalence or isolate the cause of divergence.

For a second comparison we used `--expert-cache 9500 --adapt-swaps 0 --peer-adapt-swaps 0`. All 12 prompts then produced identical UTF-8 reply hashes across A1, B1, B2 and A2. Both variants were slower with placement fixed. Use this mode to check reproducibility. The small English differences changed direction between modes.

Each mode used one A–B–B–A block on an RTX 5090 at 425 W, with 262,144 context, 32,768 resident KV tokens, INT8 KV, one slot and spec 8. After warm-up, each run used six [prompt pairs](prompts.json), fresh sessions, temperature zero, reasoning off and 320 output tokens per reply. These short requests do not measure long-context prefill or answer quality.

The [96 request records](flash.csv) use zero-based prompt indices. For each placement, language and variant, divide total tokens by the sum of `tokens / decode_tok_s` using the logged rates. Average the logged acceptance percentages across requests. Request seconds include overhead and are separate from decode time. Reply hashes cover the returned message content without normalization.

## Reproduce responsibly

1. Record the engine commit, pack hash, list hash, GPU power limit, expert placement, slot count, context, KV type, speculative window and sampling settings. Only vary the list. Use original weights for both runs.
2. Keep the samples used for ranking separate from test prompts. Include English controls, mixed-language requests, prose, code and structured tasks. Use a fresh session per request.
3. Run a fixed warm-up, then compare A (original), B (candidate), B, A with identical prompt order. Repeat the block to estimate noise. Avoid competing GPU jobs and monitor power and temperature.
4. Save the active row count, prompt length, reused prefix, time to first token, output tokens, decode time, draft acceptance, memory and a hash of each greedy reply. Check any mismatch before deployment.
5. Calculate throughput as total output tokens divided by total decode time. Report each language separately, including regressions. Larger inputs, sampling and other drafters can behave differently.

The [prompt pairs](prompts.json) are synthetic. Request exactly 320 output tokens at most and check actual completion lengths. Avoid publishing your own private prompts or responses.
