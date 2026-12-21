# Localization and code at 128K

[Per-response measurements](bias-results.csv) · [Profile definitions](BIAS.md)

Qwen3.8 Flash-Next IQ4_XS on EVO-X2 with Strata 0.1.83, DFlash2, Cyrillic draft vocabulary, spec 4 and draft confidence 0.45. Every request had 131,072 input tokens. We held the draft list fixed for all languages to isolate changes to target sampling. The new language-specific draft lists were not benchmarked together with these biases.

| Profile | Localization /44 | Code and IT /44 | Total /88 | Decode tokens/s | Draft acceptance |
| --- | ---: | ---: | ---: | ---: | ---: |
| No bias | 35 | 28 | 63 | 45.61 | 62.17% |
| D, general | 37 | 30 | 67 | 46.05 | 62.75% |
| C, coding | 37 | 32 | 69 | 46.55 | 63.52% |

Each profile used the same two prompts in 11 languages, temperature 1 and seeds 418–421. The context was a synthetic inventory ledger. English was a stress test. The requested output for English was English even though D and C penalized some English tokens.

- **loc** combined a delivery notice, a four-line printer joke and a migration instruction. Checks covered headings, times, line count, six literal strings, a language heuristic and normal completion. Low reasoning used a 192-token budget with a 1,152-token completion limit.
- **it** requested a Python interval merge function and a localized engineering note in a JSON object. Checks covered strict JSON, 32 function tests, four literals, language and normal completion. Reasoning was off with a 1,024-token limit. Strict JSON with correct code scored 40/44 in all three modes. C gained on the combined criteria. The separate isolated_tests column also counts code recoverable from incomplete JSON.

The language heuristic uses script proportions and common words for French and English. It can miss semantic errors. In a separate blinded editorial comparison of the 44 dialogues, a single AI reviewer preferred D to the control 20 times and the control 8 times, with 16 ties. C had 17 wins, 17 losses and 10 ties. These preferences motivated the general default. Native speakers did not independently verify them.

Sum passed within a task and mode to reproduce counts. Divide total tokens by total ms and multiply by 1,000 for decode throughput. Divide total accepted by total draft for acceptance. These timings exclude prefill and request transfer. Small speed differences may reflect sampling variation. Four seeds on two tasks cannot establish general quality or speed gains.
