[← LLM Language Packs](../README.md)

# יצירת טקסט בעברית

הורידו את הקובץ המתאים למודל ושמרו אותו ליד המודל המקורי. המהירות משתנה לפי המשימה.

- Qwen4-35B-A3B NVFP4 — [qwen4-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hebrew.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hebrew.bin)

גרסה 0.8.0 של Basalt אינה טוענת את הקובץ אוטומטית. שמרו את הסקריפט באותה תיקייה והריצו רק את הפקודה המתאימה למודל עם Python 3.11 ומעלה.

[Qwen4 **+13.4%** · Flash **+29.2%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-hebrew.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-hebrew.bin
```

הסקריפט ייצור עותק ויציג את פקודת ההפעלה. דרושים 33 GiB עבור Qwen4 או 82 GiB עבור Flash. כדי לחזור הפעילו את המודל המקורי.

[בדיקת מהירות](../TESTING.md) · [he](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
