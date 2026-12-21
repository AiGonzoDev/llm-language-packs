[← LLM Language Packs](../README.md)

# تسريع توليد النص العربي

نزّل ملف نموذجك وضعه بجوار النموذج الأصلي. تختلف السرعة حسب المهمة.

- Qwen4-35B-A3B NVFP4 — [qwen4-arabic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-arabic.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-arabic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-arabic.bin)

لا يحمّل Basalt 0.8.0 الملف تلقائيًا. احفظ السكربت في المجلد نفسه ونفّذ أمر نموذجك فقط باستخدام Python 3.11 أو أحدث.

[Qwen4 **+15.7%** · Flash **+39.0%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-arabic.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-arabic.bin
```

ينشئ السكربت نسخة ويعرض أمر التشغيل. وفّر 33 GiB لنموذج Qwen4 أو 82 GiB لنموذج Flash. للرجوع شغّل النموذج الأصلي.

[اختبار السرعة](../TESTING.md) · [ar](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
