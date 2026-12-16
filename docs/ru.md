[← Basalt Draft Vocab](../README.md)

# Как ускорить генерацию на русском

Скачайте файл для своей модели и положите его рядом с оригиналом. На четырёх коротких заданиях скорость генерации выросла на 13% у Qwen4 и на 33,9% у Flash с фиксированным размещением экспертов. Все ответы совпали с оригиналом.

- Qwen4-35B-A3B NVFP4 — [qwen4-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/qwen4-cyrillic.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-cyrillic.bin](https://raw.githubusercontent.com/dronsv/basalt-draft-vocab/main/presets/flash-cyrillic.bin)

В Basalt 0.8.0 простого копирования файла недостаточно. Сохраните рядом скрипт и выполните одну команду для своей модели. Понадобится Python 3.11 или новее.

[Qwen4 **+13.0%** · Flash **+33.9%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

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
