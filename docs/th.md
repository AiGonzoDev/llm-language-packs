[← LLM Language Packs](../README.md)

# สร้างข้อความภาษาไทย

ดาวน์โหลดไฟล์สำหรับโมเดลของคุณแล้ววางข้างไฟล์ต้นฉบับ ความเร็วขึ้นอยู่กับงาน

- Qwen4-35B-A3B NVFP4 — [qwen4-thai.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-thai.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-thai.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-thai.bin)

Basalt 0.8.0 ไม่โหลดไฟล์นี้โดยอัตโนมัติ บันทึกสคริปต์ในโฟลเดอร์เดียวกันแล้วใช้ Python 3.11 ขึ้นไปรันเฉพาะคำสั่งของโมเดลที่ใช้

[Qwen4 **+12.5%** · Flash **+22.4%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-thai.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-thai.bin
```

สคริปต์จะสร้างสำเนาและแสดงคำสั่งเปิดโมเดล เตรียมพื้นที่ว่าง 33 GiB สำหรับ Qwen4 หรือ 82 GiB สำหรับ Flash หากต้องการย้อนกลับให้เปิดโมเดลต้นฉบับ

[ทดสอบความเร็ว](../TESTING.md) · [th](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
