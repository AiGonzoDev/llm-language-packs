# Basalt Language Performance Packs

**Up to 44% faster decoding** in our nine-language test. Hindi on Flash-Next went from **76 to 110 tokens/s**. Russian gained **34% on Flash** and **13% on Qwen4**. All 72 preset replies matched both baseline runs.

Pick a small file that puts more of your language’s tokens on the drafter’s shortlist. The target model still checks its predictions.

Already using Strata? [Compare the actual token lists](STRATA.md) · [See the roadmap](ROADMAP.md)

The table shows decode gains across four short tasks on one RTX 5090 at 425 W. Flash used fixed expert placement. Its Korean, Japanese and Chinese results were close to flat. [Results by task and end-to-end speed](BENCHMARKS.md) · [Test your setup](TESTING.md)

## 1. Download one file for your model

Click your language for instructions. Save the `.bin` beside your **original** model. Each file is under 500 KB.

| Language | Qwen4-35B-A3B NVFP4 | Gain | Qwen3.8 Flash-Next IQ3_S | Gain |
| --- | --- | ---: | --- | ---: |
| [Русский](docs/ru.md) | [qwen4-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-cyrillic.bin) | +13.0% | [flash-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-cyrillic.bin) | +33.9% |
| [العربية](docs/ar.md) | [qwen4-arabic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-arabic.bin) | +15.7% | [flash-arabic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-arabic.bin) | +39.0% |
| [Ελληνικά](docs/el.md) | [qwen4-greek.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-greek.bin) | +16.7% | [flash-greek.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-greek.bin) | +32.4% |
| [עברית](docs/he.md) | [qwen4-hebrew.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-hebrew.bin) | +13.4% | [flash-hebrew.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-hebrew.bin) | +29.2% |
| [हिन्दी](docs/hi.md) | [qwen4-devanagari.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-devanagari.bin) | +25.9% | [flash-devanagari.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-devanagari.bin) | +44.0% |
| [ไทย](docs/th.md) | [qwen4-thai.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-thai.bin) | +12.5% | [flash-thai.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-thai.bin) | +22.4% |
| [한국어](docs/ko.md) | [qwen4-hangul.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-hangul.bin) | +10.7% | [flash-hangul.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-hangul.bin) | +0.2% |
| [日本語](docs/ja.md) | [qwen4-japanese.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-japanese.bin) | +14.2% | [flash-japanese.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-japanese.bin) | +1.0% |
| [简体中文](docs/zh.md) | [qwen4-han.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-han.bin) | +21.9% | [flash-han.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-han.bin) | +1.6% |

## 2. Activate it

**Basalt 0.8.0** needs a separate model copy. Save [apply_preset.py](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/apply_preset.py) in the same folder and run **one** command there with Python 3.11+. No packages required.

```sh
# Russian on Qwen4
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-cyrillic.bin

# Russian on Flash
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-cyrillic.bin
```

For another language, change the `.bin` filename. On Windows use `py -3.11` or a newer Python. Allow 33 GiB free for Qwen4 or 82 GiB for Flash. The helper checks the pack and preset, prints the script name and active base size, then prints the command to start your new model. Add `--check` for a quick header and preset check without copying.

**Already have a build that supports binary Qwen overrides?** Skip the copy. Add `--draft-vocab qwen4-cyrillic.bin` or the matching filename to your usual launch command. Stock 0.8.0 only supports this flag for Inkling. Basalt does not automatically pick up files in the model directory.

## 3. Check the result

Look for `draft head over` (Qwen4) or `draft head tiers` (Flash) in the startup log. Russian should show **58,720** or **58,963** base rows respectively. Use the original model without an override to switch back.

[Run the benchmark](TESTING.md) · [Build a list for another pack or language](GUIDE.md) · [Basalt feature request #2920](https://github.com/jesdga95/basalt/issues/2920)

Independent MIT-licensed tools. The presets contain token IDs only. Model and Basalt licenses remain separate.
