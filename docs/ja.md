[← LLM Language Packs](../README.md)

# 日本語の文章生成

お使いのモデルに合うファイルをダウンロードし、元のモデルと同じフォルダーに保存します。速度はタスクによって変わります。

- Qwen4-35B-A3B NVFP4 — [qwen4-japanese.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-japanese.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-japanese.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-japanese.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

DFlash 2 の起動コマンドに次のオプションを追加します。モデルのコピーは不要です。元の語彙に戻すにはオプションを外してサーバーを再起動します。

`--draft-vocab qwen4-japanese.bin`

[Qwen4 **+14.2%** · Flash **+1.0%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-japanese.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-japanese.bin
```

コピーが作成され、起動コマンドが表示されます。Qwen4 には 33 GiB、Flash には 82 GiB の空き容量が必要です。元に戻すには元のモデルを起動します。

</details>

[速度を測る](../TESTING.md) · [ja](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
