# Measurements and comparison protocol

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
