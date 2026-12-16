# Generate Russian text up to 39% faster in Basalt

**Give the drafter more of the tokens your language uses.** In our Russian tests, Flash-Next went from **183 to 250 tokens/s** with adaptive expert placement (+36.5%). With fixed placement, it went from **86 to 120 tokens/s** (+39.2%). Qwen4 gained **12.3%**. English stayed within 1%.

These are short generation tests on one RTX 5090 at 425 W. Speed depends on the model, language and task. [See the measurements and output checks](BENCHMARKS.md).

## 1. Download one file for your model

Click your language for instructions. Save the `.bin` beside your **original** model. Each file is under 500 KB.

| Language | Qwen4-35B-A3B NVFP4 | Qwen3.8 Flash-Next IQ3_S |
| --- | --- | --- |
| [Русский](docs/ru.md) | [qwen4-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-cyrillic.bin) | [flash-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-cyrillic.bin) |
| [العربية](docs/ar.md) | [qwen4-arabic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-arabic.bin) | [flash-arabic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-arabic.bin) |
| [Ελληνικά](docs/el.md) | [qwen4-greek.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-greek.bin) | [flash-greek.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-greek.bin) |
| [עברית](docs/he.md) | [qwen4-hebrew.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-hebrew.bin) | [flash-hebrew.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-hebrew.bin) |
| [हिन्दी](docs/hi.md) | [qwen4-devanagari.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-devanagari.bin) | [flash-devanagari.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-devanagari.bin) |
| [ไทย](docs/th.md) | [qwen4-thai.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-thai.bin) | [flash-thai.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-thai.bin) |
| [한국어](docs/ko.md) | [qwen4-hangul.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-hangul.bin) | [flash-hangul.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-hangul.bin) |
| [日本語](docs/ja.md) | [qwen4-japanese.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-japanese.bin) | [flash-japanese.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-japanese.bin) |
| [简体中文](docs/zh.md) | [qwen4-han.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-han.bin) | [flash-han.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-han.bin) |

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
