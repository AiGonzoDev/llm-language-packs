[← LLM Language Packs](../README.md)

# हिंदी में टेक्स्ट तैयार करें

अपने मॉडल की फ़ाइल डाउनलोड करके मूल मॉडल के पास रखें। गति काम के अनुसार बदलती है।

- Qwen4-35B-A3B NVFP4 — [qwen4-devanagari.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-devanagari.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-devanagari.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-devanagari.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

DFlash 2 शुरू करने की कमांड में यह विकल्प जोड़ें। मॉडल की कॉपी बनाने की ज़रूरत नहीं है। मूल शब्दावली पर लौटने के लिए विकल्प हटाकर सर्वर फिर से शुरू करें।

`--draft-vocab qwen4-devanagari.bin`

[Qwen4 **+25.9%** · Flash **+44.0%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-devanagari.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-devanagari.bin
```

स्क्रिप्ट एक कॉपी बनाएगी और उसे चलाने का कमांड दिखाएगी। Qwen4 के लिए 33 GiB या Flash के लिए 82 GiB खाली रखें। वापस जाने के लिए मूल मॉडल चलाएँ।

</details>

[गति की जाँच](../TESTING.md) · [hi](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
