# How do these packs compare with Strata?

Both projects use lists of token IDs to guide speculative decoding. [Strata already ships language presets and locale selection](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/strata_control/drafting.py). If you run Strata, start with its bundled presets. For Basalt, use the [download for your exact model](README.md).

## Strata files in Basalt

A standalone check using the Qwen4 validation and tier split from [Basalt #2177](https://github.com/jesdga95/basalt/pull/2177) accepted [Strata v0.2.34 Cyrillic](https://github.com/Niko1221/Strata/blob/v0.2.34/terminal/data/draft_vocab_cyrillic.bin). Its first tier matches Strata English. For DFlash-2, compare the raw file against a globally sorted copy to isolate the tier boundary. The Latin file has four descents and fails this Basalt check. These are file checks only. GPU performance remains unmeasured.

## What actually differs?

We compared the raw files as little-endian 32-bit integers. For each file we counted the IDs before its first descending pair and the IDs in the entire file. This describes the file layout. Each engine controls how it uses those IDs.

| File | First ascending run | Total IDs |
| --- | ---: | ---: |
| [Strata Cyrillic](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/data/draft_vocab_cyrillic.bin) | 40,525 | 58,963 |
| [Basalt Qwen4 Cyrillic](presets/qwen4-cyrillic.bin) | 58,720 | 124,494 |
| [Basalt Flash Cyrillic](presets/flash-cyrillic.bin) | 58,963 | 124,737 |
| [Strata Arabic](https://github.com/Niko1221/Strata/blob/4f07a6b1821ddb9f367ed113d68341d7761b1ceb/terminal/data/draft_vocab_arabic.bin) | 40,525 | 49,318 |
| [Basalt Qwen4 Arabic](presets/qwen4-arabic.bin) | 49,035 | 114,809 |
| [Basalt Flash Arabic](presets/flash-arabic.bin) | 49,278 | 115,052 |

**Cyrillic:** The Flash base contains exactly the same set of 58,963 IDs as Strata’s entire Cyrillic file. The Qwen4 base is a subset with 243 fewer IDs. Both Basalt presets promote 18,438 Cyrillic IDs into the base and retain 65,774 secondary IDs from their respective packs.

**Arabic:** The Flash base is a subset of Strata’s Arabic file with 40 fewer IDs. The Qwen4 base has 283 fewer. Matching a language name does not guarantee identical selection.

## Why order matters in Basalt

In the tested Basalt configuration, Qwen4 DFlash 2 uses the first ascending tier as its fixed shortlist. Flash-Next MTP can also use a second tier. Reading Strata’s Cyrillic file with Basalt’s tier rule would put the 18,438 extra IDs after the first boundary. Our generator promotes them before that boundary. See [how lists are built](GUIDE.md#why-the-first-tier-matters).

Numeric ID overlap alone cannot establish tokenizer compatibility or the speed of another engine. Our [benchmarks](BENCHMARKS.md) compare each model with its original Basalt list. We have not measured Strata against Basalt.
