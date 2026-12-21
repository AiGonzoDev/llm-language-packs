[← LLM Language Packs](../README.md)

# 中文文本生成

下载与你的模型匹配的文件，放在原始模型所在的文件夹中。速度因任务而异。

- Qwen4-35B-A3B NVFP4 — [qwen4-han.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-han.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-han.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-han.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

在 DFlash 2 启动命令中添加以下参数，无需复制模型。移除参数并重启服务器即可恢复默认词表。

`--draft-vocab qwen4-han.bin`

[Qwen4 **+21.9%** · Flash **+1.6%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-han.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-han.bin
```

脚本会创建副本并显示启动命令。Qwen4 需要 33 GiB 可用空间，Flash 需要 82 GiB。要恢复原来的设置，请启动原始模型。

</details>

[测试速度](../TESTING.md) · [zh](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
