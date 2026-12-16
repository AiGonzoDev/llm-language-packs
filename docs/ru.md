[← Basalt Draft Vocab](../README.md)

# Как ускорить генерацию на русском

Скачайте файл для своей модели и положите его рядом с оригиналом. В тесте на русском Qwen4 ускорилась на 12,3%, Flash — на 36,5% при адаптивном размещении экспертов и на 39,2% при фиксированном.

- Qwen4-35B-A3B NVFP4 — [qwen4-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-cyrillic.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-cyrillic.bin)

В Basalt 0.8.0 простого копирования файла недостаточно. Сохраните рядом скрипт и выполните одну команду для своей модели. Понадобится Python 3.11 или новее.

[apply_preset.py](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-cyrillic.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-cyrillic.bin
```

Скрипт создаст копию и покажет команду запуска. Оставьте 33 ГиБ для Qwen4 или 82 ГиБ для Flash. Для отката запустите оригинал.

[Проверка скорости](../TESTING.md) · [ru](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
