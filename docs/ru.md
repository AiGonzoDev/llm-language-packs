[← LLM Language Packs](../README.md)

# Как ускорить генерацию на русском

[Словари и смещения для Qwen3.8 Flash](https://github.com/AiGonzoDev/llm-language-packs/releases/download/v0.2.0/qwen38-flash-bias.zip) · [Результаты при 128К](../BIAS-BENCH.md)

Для обычного текста используйте `ru.bias.json` (D), для программирования — `ru.coding.bias.json` (C). Содержимое одного JSON добавляется в запрос к совместимому серверу. Словарь `ru.bin` загружается отдельно. Для исходных вероятностей оставьте только словарь.

**Русский, английский и код на Qwen4.** [Смешанный словарь](../presets/qwen4-ru-en-code.bin) дал +2,2% к Stock на [32 агентских задачах](../AGENT-BENCH.md). В сборке с [#2177](https://github.com/jesdga95/basalt/pull/2177) добавьте к запуску DFlash-2 `--draft-vocab qwen4-ru-en-code.bin`. Проверьте 69 737 строк в журнале. Для отката уберите параметр и перезапустите сервер. На 0.8.0 подставьте имя этого файла в команду для Qwen4 ниже.

**Задачи на русском.** Скачайте файл для своей модели и положите его рядом с оригиналом. На четырёх коротких заданиях скорость генерации выросла на 13% у Qwen4 и на 33,9% у Flash с фиксированным размещением экспертов. Все ответы совпали с оригиналом.

- Qwen4-35B-A3B NVFP4 — [qwen4-cyrillic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-cyrillic.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-cyrillic.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-cyrillic.bin)

В Basalt 0.8.0 простого копирования файла недостаточно. Сохраните рядом скрипт и выполните одну команду для своей модели. Понадобится Python 3.11 или новее.

[Qwen4 **+13.0%** · Flash **+33.9%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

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
