[← LLM Language Packs](../README.md)

# 한국어 텍스트 생성

사용하는 모델에 맞는 파일을 내려받아 원본 모델과 같은 폴더에 저장하세요. 속도는 작업에 따라 달라집니다.

- Qwen4-35B-A3B NVFP4 — [qwen4-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-hangul.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-hangul.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-hangul.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

DFlash 2 실행 명령에 다음 옵션을 추가하세요. 모델을 복사할 필요가 없습니다. 기본 어휘로 돌아가려면 옵션을 제거하고 서버를 다시 시작하세요.

`--draft-vocab qwen4-hangul.bin`

[Qwen4 **+10.7%** · Flash **+0.2%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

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

</details>

[속도 측정](../TESTING.md) · [ko](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
