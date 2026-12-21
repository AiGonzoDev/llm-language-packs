# LLM Language Packs

Want faster replies in your language? Start with **vocab**. Want the model to stay in that language? Try **bias**. You can use either one on its own.

Imagine asking a model to write in Russian and keep the function name `reset` in English.

- **Vocab helps with speed.** A small draft model suggests what comes next. A Russian shortlist gives it more useful pieces of Russian words to choose from. When the main model accepts more suggestions at once, it can finish sooner. The main model still checks each suggestion.
- **Bias helps with word choice.** It gently lowers the odds of selected tokens from other languages when the main model chooses its next word or word fragment. The coding profile leaves many technical terms such as `reset` alone. The model can still translate a name or change a detail, so check exact strings.

These are independent tools for local models. Speed depends on the model, draft decoder and workload. Bias can change the answer and is optional.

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

**Qwen4 builds with [#2177](https://github.com/jesdga95/basalt/pull/2177)** can load a file directly. Add `--draft-vocab qwen4-ru-en-code.bin` to your DFlash-2 command. Check for 69,737 base rows. Remove the flag and restart to revert.

**Basalt 0.8.0** needs a separate model copy. Save [apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py) in the same folder and run **one** command there with Python 3.11+. No packages required.

```sh
# Russian on Qwen4
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-cyrillic.bin

# Russian on Flash
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-cyrillic.bin
```

For another language, change the `.bin` filename. On Windows use `py -3.11` or a newer Python. Allow 33 GiB free for Qwen4 or 82 GiB for Flash. The helper checks the pack and preset, prints the script name and active base size, then prints the command to start your new model. Add `--check` for a quick header and preset check without copying.

Stock 0.8.0 only supports the override flag for Inkling. Basalt does not automatically pick up files in the model directory.

## 3. Check the result

Look for `draft head over` (Qwen4) or `draft head tiers` (Flash) in the startup log. Russian should show **58,720** or **58,963** base rows respectively. Use the original model without an override to switch back.

[Run the benchmark](TESTING.md) · [Build a list for another pack or language](GUIDE.md) · [Basalt feature request #2920](https://github.com/jesdga95/basalt/issues/2920)

Independent MIT-licensed tools. The presets contain token IDs only. Model and Basalt licenses remain separate.
