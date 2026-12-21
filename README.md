# LLM Language Packs

## Vocab helps generate text faster

A model writes text in small pieces called **tokens**. A token can be a word, part of a word or a symbol. In speculative decoding, a **predictor** proposes a continuation and the main model checks several tokens in one step.

| Predictor | Example model | Engine |
| --- | --- | --- |
| [MTP](https://github.com/jesdga95/basalt/blob/65d4735031df982ef7f6528e328395ae94562a74/docs/models/qwen38-flash-next.md) | Qwen3.8 Flash-Next | Basalt |
| [DSpark](https://github.com/jesdga95/basalt/blob/65d4735031df982ef7f6528e328395ae94562a74/docs/models/deepseek41.md) | DeepSeek V4.1 Flash 1214 | Basalt, [libosmos](https://huggingface.co/firelzrd/DeepSeek-V4.1-Flash-1214-DSpark-MRE-osmos) |
| [DFlash 2](https://github.com/jesdga95/basalt/blob/65d4735031df982ef7f6528e328395ae94562a74/docs/models/qwen4-35b-a3b.md) | Qwen4-35B-A3B | Basalt, [Strata](https://github.com/Niko1221/Strata/blob/7c98495a367b22cd968bb46f0a474058dbaf377b/docs/QWEN4_35B.md) |

We optimize a shortlist of candidate tokens called the **draft vocab** for compatible Qwen configurations. DSpark is an example of a predictor. The Qwen lists here do not work with DeepSeek.

Both the size and contents of the shortlist affect speed.

- **Too large** and the predictor spends more computation scoring candidates at each step.
- **Missing common tokens** and the predictor misses more often. If a frequent Russian word fragment is missing from the available candidates, the predictor cannot propose it. The main model has to correct the guess, and fewer tokens are accepted per step.

We tune the shortlist for the language and workload to keep proposals cheap and get more of them accepted. The main model keeps its full vocabulary.

## Bias helps keep the answer in your language

A model trained heavily on Chinese and English may sometimes switch to those languages in a Russian answer. **Logit bias** changes the odds of selected tokens just before the main model picks the next one.

For example, the Russian profile leaves Russian tokens unchanged, lowers the scores of Chinese characters more strongly and applies a smaller penalty to English word pieces. Russian tokens become relatively more likely. This can reduce unwanted language switches, though it cannot guarantee a better translation.

For code, English words are often essential. Penalizing a keyword like `return` or a function name like `reset` can spoil a program. The **coding profile (C)** exempts many technical English tokens. Use **general (D)** for ordinary writing. Use vocab alone if you want to keep the original sampling probabilities.

[Download Qwen3.8 Flash packs](https://github.com/AiGonzoDev/llm-language-packs/releases/download/v0.2.0/qwen38-flash-bias.zip) · [Build from a Basalt pack](GUIDE.md) · [Bias profiles](BIAS.md) · [128K results](BIAS-BENCH.md) · [Strata](STRATA.md)

## Choose a starting point

| Goal | Use |
| --- | --- |
| General writing or translation | **D** (default), `ru.bias.json` for Russian |
| Code with localized explanations | **C**, `ru.coding.bias.json` protects selected technical tokens |
| Preserve the original sampling distribution | Load the draft list alone and omit `logit_bias` |
| Qwen4 with Russian, English and code | [Mixed draft list](presets/qwen4-ru-en-code.bin) and [32-task benchmark](AGENT-BENCH.md) |

The Flash archive contains **11 draft lists and 22 bias maps** for Russian, Arabic, Greek, Hebrew, Hindi, Thai, Korean, Japanese, Chinese, French and English. Use only with a matching tokenizer. The English profile reproduces a stress test that penalizes some English tokens. For ordinary English, start with the draft list alone.

After [Python setup](GUIDE.md), generate one language or a complete set in a new directory.

```sh
python qwen_draft_vocab.py model.basalt ru.bin --language ru
python qwen_draft_vocab.py model.basalt generated --language all --profile both
```

Pass one JSON file's contents as request fields to a server that supports large `logit_bias` maps. Loading a binary does not enable bias. We tested the maps on Strata with Qwen3.8 Flash-Next. The generator reads Basalt packs. Rebuild for a different tokenizer.

## Draft vocabulary benchmarks

**Russian, English and code on Qwen4?** Try [RU + EN + code](presets/qwen4-ru-en-code.bin). Across 32 agent tasks, decoding averaged **699.34 tokens/s** versus 684.12 stock (+2.2%) and 691.54 with Cyrillic. [Results and limitations](AGENT-BENCH.md)

**Writing in one language?** The nine presets per model below keep the stock base and add tokens by script. On four short Russian tasks, Qwen4 gained 13% and Flash gained 34%. These numbers apply to that workload. All 72 preset replies matched both baseline runs.

Pick a small file that puts more of your language’s tokens on the drafter’s shortlist. The target model still checks its predictions.

Already using Strata? [Compare the actual token lists](STRATA.md) · [See the roadmap](ROADMAP.md)

The table shows decode gains across four short tasks on one RTX 5090 at 425 W. Flash used fixed expert placement. Its Korean, Japanese and Chinese results were close to flat. [Results by task and end-to-end speed](BENCHMARKS.md) · [Test your setup](TESTING.md)

## 1. Download a Basalt preset for your model

Click your language for instructions. Save the `.bin` beside your **original** model. Each file is under 550 KB.

| Language | Qwen4-35B-A3B NVFP4 | Gain | Qwen3.8 Flash-Next IQ3_S | Gain |
| --- | --- | ---: | --- | ---: |
| [Русский](docs/ru.md) | [qwen4-cyrillic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-cyrillic.bin) | +13.0% | [flash-cyrillic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-cyrillic.bin) | +33.9% |
| [العربية](docs/ar.md) | [qwen4-arabic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-arabic.bin) | +15.7% | [flash-arabic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-arabic.bin) | +39.0% |
| [Ελληνικά](docs/el.md) | [qwen4-greek.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-greek.bin) | +16.7% | [flash-greek.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-greek.bin) | +32.4% |
| [עברית](docs/he.md) | [qwen4-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hebrew.bin) | +13.4% | [flash-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hebrew.bin) | +29.2% |
| [हिन्दी](docs/hi.md) | [qwen4-devanagari.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-devanagari.bin) | +25.9% | [flash-devanagari.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-devanagari.bin) | +44.0% |
| [ไทย](docs/th.md) | [qwen4-thai.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-thai.bin) | +12.5% | [flash-thai.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-thai.bin) | +22.4% |
| [한국어](docs/ko.md) | [qwen4-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hangul.bin) | +10.7% | [flash-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hangul.bin) | +0.2% |
| [日本語](docs/ja.md) | [qwen4-japanese.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-japanese.bin) | +14.2% | [flash-japanese.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-japanese.bin) | +1.0% |
| [简体中文](docs/zh.md) | [qwen4-han.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-han.bin) | +21.9% | [flash-han.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-han.bin) | +1.6% |

## 2. Activate it

**[Basalt 0.10.0](https://github.com/jesdga95/basalt/releases/tag/v0.10.0) and Qwen4** support `--draft-vocab FILE` directly. Keep your original model. Add one of these options to your existing DFlash 2 command.

```sh
# Russian
--draft-vocab qwen4-cyrillic.bin

# Russian, English and code
--draft-vocab qwen4-ru-en-code.bin
```

Choose the Qwen4 file for your language from the table above. Basalt reads the file at startup. Remove the option and restart to restore the stock vocabulary. [Qwen4 format and supported heads](https://github.com/jesdga95/basalt/blob/v0.10.0/docs/models/qwen4-35b-a3b.md#L155-L164).

<details>
<summary>Flash-Next and older builds without a compatible override</summary>

Check support for your specific model first. If it lacks a draft vocabulary override, save [apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py) beside the matching preset. Python 3.11+ is sufficient. This fallback writes a separate copy. Allow 82 GiB for Flash or 33 GiB for legacy Qwen4.

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-cyrillic.bin
```

Add `--check` to validate the pack and preset before copying. Start the original model to revert.

</details>

## 3. Check the result

Look for `draft head over` (Qwen4) or `draft head tiers` (Flash) in the startup log. Russian should show **58,720** (69,737 for RU/EN/code) or **58,963** base rows respectively. Use the original model without an override to switch back.

[Run the benchmark](TESTING.md) · [Build a list for another pack or language](GUIDE.md) · [Basalt feature request #2920](https://github.com/jesdga95/basalt/issues/2920)

Independent MIT-licensed tools. The presets contain token IDs only. Model and Basalt licenses remain separate.
