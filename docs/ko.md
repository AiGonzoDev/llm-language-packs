[← LLM Language Packs](../README.md)

# 한국어 텍스트 생성

사용하는 모델에 맞는 파일을 내려받아 원본 모델과 같은 폴더에 저장하세요. 속도는 작업에 따라 달라집니다.

- Qwen4-35B-A3B NVFP4 — [qwen4-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hangul.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hangul.bin)

Basalt 0.8.0은 파일을 자동으로 불러오지 않습니다. 스크립트를 같은 폴더에 저장한 뒤 Python 3.11 이상에서 해당 모델의 명령만 실행하세요.

[Qwen4 **+10.7%** · Flash **+0.2%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-hangul.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-hangul.bin
```

스크립트가 복사본을 만들고 실행 명령을 표시합니다. Qwen4는 33 GiB, Flash는 82 GiB의 여유 공간이 필요합니다. 되돌리려면 원본 모델을 실행하세요.

[속도 측정](../TESTING.md) · [ko](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
