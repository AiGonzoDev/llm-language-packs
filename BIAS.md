# Generate draft vocabularies and static logit bias

Follow the [Python setup](GUIDE.md) first. Use the same Qwen pack as the inference engine. The generator needs the model's tokenizer, token types, merges and original draft IDs. It does not need a GPU or a running server.

```sh
# General (D) is the default with --language
python qwen_draft_vocab.py model.basalt ru.bin --language ru

# Coding (C), optionally adding sample IDs to the draft list
python qwen_draft_vocab.py model.basalt code.bin --language ru --profile coding --sample code.txt --top 2048

# Create a NEW directory with 11 binaries and both profiles for each language
python qwen_draft_vocab.py model.basalt generated --language all --profile both
```

Use a new filename or directory. Single-language builds also support `--pack-copy`. The bias stays in a separate JSON file. Existing script, block and sample commands without `--language` still write only the draft output. Extra scripts, blocks and samples expand the shortlist only. They do not change the bias policy.

## Use the two outputs independently

- Load the binary (for example `generated/ru.bin`) as a draft vocabulary using the [engine instructions](README.md). It contains the same IDs for C and D given the same input options.
- Choose **one** JSON file. Use `generated/ru.bias.json` for general text or `generated/ru.coding.bias.json` for coding. Each contains a single request field, `logit_bias`, with decimal token IDs as keys. Merge it into the request for the target model if the server accepts it. Loading a binary alone does not activate bias.

```python
import json
from pathlib import Path

fields = json.loads(Path("generated/ru.coding.bias.json").read_text(encoding="utf-8"))
request = {"model": model, "messages": messages, **fields}
```

Omit the field for unbiased sampling. Verify server support, request size limits and tokenizer identity first. The maps can exceed 200,000 entries. The Strata experiment used per-request bias, including reasoning when enabled. No inference engine is patched here. Larger requests may add overhead. For structured output, validate identifiers, syntax and code separately.

## Languages

| Code | Draft expansion |
| --- | --- |
| ru | Cyrillic |
| ar | Arabic |
| el | Greek |
| he | Hebrew |
| hi | Devanagari |
| th | Thai |
| ko | Hangul |
| ja | Han, Hiragana and Katakana |
| zh | Han |
| fr | French accented Latin pieces and combining marks |
| en | Space-prefixed words in the English list |

## Profiles

| Token class | general / D | coding / C |
| --- | ---: | ---: |
| English word pieces | −0.10 | −0.30 |
| Technical English pieces | −0.10 | 0 |
| Other non-target scripts | −0.45 | −0.45 |
| Han outside zh, ja and ko | −3 | −3 |

The maps cover the full target vocabulary. Zero entries are omitted. Only complete letter and combining-mark tokens with a letter are eligible after stripping surrounding whitespace. Special tokens, invalid byte fragments, numbers and punctuation stay neutral. Target scripts are preserved subject to the English rule below.

The experiment approximates English with ASCII alphabetic tokens. For **fr**, only space-prefixed forms in the 10,803-word English list are eligible, preserving other shared Latin pieces. For **en**, the original stress test deliberately applies the English penalty even to English output. Omit the JSON for ordinary English if this is undesirable.

`bias_data/english.words` contains token spellings selected by the previous English versus French Hunspell comparison. It is a heuristic. `bias_data/technical.words` freezes the 708 IT terms, language keywords, built-ins and prefixes from the C benchmark. C also protects matching subwords of at least three letters from case and separator variants. IDs are recomputed from each tokenizer. No dictionary lookup runs during decoding.

The 128K comparison used Qwen3.8 Flash-Next with the Cyrillic draft preset for every language. Matching its bias maps does not establish a quality or speed gain for a different draft list, tokenizer or model.
