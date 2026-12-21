[← LLM Language Packs](../README.md)

# Παραγωγή κειμένου στα ελληνικά

Κατεβάστε το αρχείο για το μοντέλο σας και αποθηκεύστε το δίπλα στο πρωτότυπο. Η ταχύτητα εξαρτάται από την εργασία.

- Qwen4-35B-A3B NVFP4 — [qwen4-greek.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/qwen4-greek.bin)
- Qwen3.8 Flash-Next IQ3_S — [flash-greek.bin](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/presets/flash-greek.bin)

**Qwen4 · [Basalt 0.10.0](../README.md#2-activate-it)**

Προσθέστε αυτή την επιλογή στην εντολή εκκίνησης του DFlash 2. Δεν χρειάζεται αντίγραφο του μοντέλου. Για επαναφορά αφαιρέστε την επιλογή και επανεκκινήστε τον διακομιστή.

`--draft-vocab qwen4-greek.bin`

[Qwen4 **+16.7%** · Flash **+32.4%** · RTX 5090 · 425 W · 4 × 192](../BENCHMARKS.md)

<details>
<summary>Flash-Next / Qwen4 0.8.0 · Python 3.11+</summary>

[apply_preset.py](https://raw.githubusercontent.com/AiGonzoDev/llm-language-packs/main/apply_preset.py)

**Qwen4**

```sh
python3 apply_preset.py Qwen4-35B-A3B-NVFP4.basalt qwen4-greek.bin
```

**Flash**

```sh
python3 apply_preset.py qwen3.8-flash-next-iq3_s.basalt flash-greek.bin
```

Το πρόγραμμα δημιουργεί αντίγραφο και εμφανίζει την εντολή εκκίνησης. Χρειάζεστε 33 GiB για Qwen4 ή 82 GiB για Flash. Για επαναφορά ανοίξτε το αρχικό μοντέλο.

</details>

[Μέτρηση ταχύτητας](../TESTING.md) · [el](../suite.json) · [Qwen4 / Flash](../BENCHMARKS.md)
