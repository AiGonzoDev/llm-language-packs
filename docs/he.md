[← LLM Language Packs](../README.md)

# יצירת טקסט בעברית

הורידו את הקובץ המתאים למודל ושמרו אותו ליד המודל המקורי. המהירות משתנה לפי המשימה.

- Qwen4-35B-A3B NVFP4 — [qwen4-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hebrew.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-hebrew.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hebrew.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

הוסיפו את האפשרות הבאה לפקודת ההפעלה של DFlash 2. אין צורך להעתיק את המודל. כדי לחזור למילון המקורי, הסירו את האפשרות והפעילו מחדש את השרת.

`--draft-vocab qwen4-hebrew.bin`

[Qwen4 **+13.4%** · Flash **+29.2%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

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

</details>

[בדיקת מהירות](../TESTING.md) · [he](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
