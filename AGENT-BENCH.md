# Qwen4 DFlash-2 on mixed agent tasks

32 prompts, two passes per configuration, eight prompts each for fixes, reviews, code and patches. RTX 5090 at 425 W, NVFP4, spec 8, 1,024 context rows, INT8 KV, one slot. Experimental 0.8.0 loader. These archived measurements predate the upstream loader.

| Metric | Stock | Cyrillic | RU + EN + code |
|---|---:|---:|---:|
| Active static IDs | 40,282 | 58,720 | 69,737 |
| Decode tokens/s | 684.12 | 691.54 | 699.34 |
| Accepted drafts | 63.033% | 64.060% | 64.795% |
| Russian direct tokens/s | 628.01 | 652.56 | 658.55 |
| English direct tokens/s | 723.41 | 716.92 | 726.98 |
| Code tasks tokens/s | 750.59 | 746.77 | 757.65 |

Language and task rows overlap. The Cyrillic preset lost speed on English direct requests. Two passes on one GPU give limited evidence for small differences. All outputs matched the reference in this run, with 186 of 192 generations reaching the length cap. This measures decoding, without evaluating solution quality.

[Raw data](agent-results.csv) uses stock, flat and plus in table order. Divide total tokens by total ms and multiply by 1,000. Divide total accepted by total draft for acceptance. English direct combines en and en2. The overall result includes think.

The mixed first tier keeps Cyrillic and adds 4,325 programming IDs and 8,192 IDs from model replies, with 1,500 shared. The benchmark loaded only the first tier for flat and plus. The distributed presets have byte-identical first tiers and keep remaining secondary IDs for pack compatibility. Six IDs moved from the secondary tier into the mixed first tier. No mixed Flash or MTP result is implied.
