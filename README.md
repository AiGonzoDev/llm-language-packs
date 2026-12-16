# Basalt Draft Vocab

Build a multilingual draft token list for **Qwen4-35B-A3B** or **Qwen3.8 Flash-Next** from the exact Basalt pack you use. Pick writing systems, supply local UTF-8 examples, or combine both. Generation runs offline on the CPU. No GPU or training is required to build the list.

This is an independent companion to [Basalt #2920](https://github.com/jesdga95/basalt/issues/2920). It uses Basalt's own tokenizer and model reader. No weights, model outputs or sample corpora are distributed.

## Choose an output

| Your engine | Output | Disk requirement |
| --- | --- | --- |
| Stock Basalt 0.8.0 with Qwen | Use `--pack-copy` to create a separate single-file pack | Space for a second model and filesystem overhead |
| Build with external Qwen draft-list support, such as the proposal in [#2177](https://github.com/jesdga95/basalt/pull/2177) | Generate a small `.bin` and pass it to the engine as `--draft-vocab FILE` | Usually under 1 MiB |

Check support for your **specific model**. Stock 0.8.0 lists a runtime flag for Inkling that does not enable Qwen overrides. Inkling text lists are incompatible with this binary format.

## Quick start

Use Python 3.12+ in a virtual environment. Clone the two repositories side by side. The Basalt checkout supplies `model_file.py` and `tokenizer.py`. No engine build is needed for these steps.

```sh
git clone https://github.com/jesdga95/basalt.git --branch v0.8.0 --depth 1
git clone https://github.com/dronsv/basalt-draft-vocab.git
cd basalt-draft-vocab
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH="$(cd ../basalt/tools && pwd)"
python -m unittest -v
python qwen_draft_vocab.py model.basalt cyr.bin --block Cyrillic
```

On Windows use PowerShell with `py -3.12 -m venv .venv`, `.\.venv\Scripts\Activate.ps1` and `$env:PYTHONPATH = (Resolve-Path ..\basalt\tools).Path`. Use a trusted checkout. Python imports code from this path.

Replace `model.basalt` with your pack's path. Choose a new output name each time. For a stock 0.8.0 installation, generate the candidate directly from the original and load that copy:

```sh
python qwen_draft_vocab.py model.basalt model-cyr.basalt --block Cyrillic --pack-copy
basalt serve model-cyr.basalt --spec 8
```

The optional copy path uses Basalt's v3 writer, checks content hashes and unchanged section offsets for every other section, and verifies the new pack before linking it into place. It requires a single-file input and a filesystem supporting hard links. It refuses to overwrite a file. Keep the original and use it for rollback. Copying and re-reading a large pack can take several minutes.

## How to choose tokens

```sh
# Multiple scripts, combined as a union
python qwen_draft_vocab.py model.basalt mixed.bin --script Greek --script Arabic

# Target a language or domain with examples of the answers you want
python qwen_draft_vocab.py model.basalt fr.bin --sample french.txt --top 4096 --eval unseen-fr.txt

# Combine a full block with up to 2,048 additional sample IDs
python qwen_draft_vocab.py model.basalt combined.bin --block Cyrillic --sample code.txt --top 2048
```

- **Block** selects a Unicode range. `--block Cyrillic` reproduces the U+0400–U+04FF experiment. **Script** uses the Unicode Script property across blocks. Names come from the pinned Python `regex` library. For Japanese, consider Han, Hiragana and Katakana together.
- **Samples** work well for shared scripts or specialist terms. Use representative assistant replies. Repeated files pool token counts, so balance the amount of text per language. Each line is tokenized separately. Equal frequencies favor the lower ID.
- **Budget** with `--top` caps only extra sample IDs after block and script selection. Without it, every observed ID is eligible. Start small and compare several budgets. Full Latin or Han expansions can be expensive.
- **Evaluation** with `--eval` measures what fraction of token occurrences in separate text belong to the static base before and after. Keep training and evaluation content disjoint. The tool rejects the same file in both roles. Coverage excludes dynamic context rows and does not predict speed or answer quality by itself.
- **Privacy** matters. Use sanitized examples and keep corpora and derived ID lists private. IDs can be decoded back into vocabulary fragments. Only use trusted model files.

## Why the first tier matters

A speculative drafter proposes tokens and the target model verifies them. If a frequent output token is outside the shortlist, the drafter may miss it unless a dynamic context row supplies it. A larger shortlist can improve acceptance but increases the cost per draft step.

Basalt's list contains little-endian signed 32-bit IDs. The first descending pair separates two ascending tiers. DFlash 2 uses the first tier as its fixed list. Flash-Next MTP can also score the second tier. Appending IDs at the end can leave DFlash 2 unchanged.

The tool preserves the base, promotes selected IDs, removes duplicates from the second tier, and reserves 1,024 context rows. It never changes token IDs, target weights or n-gram embeddings. Regenerate for each pack even when vocabulary sizes match. Packs with newer or already customized lists may produce different counts.

## Verify the change

Inspect the engine log for `draft head over` or `draft head tiers`. Compare active base rows with the generator's summary. If they differ, check the selected pack, the container mount and the drafter. Keep exact verification enabled. Compare greedy output hashes before considering a rollout.

See [benchmarks and limitations](BENCHMARKS.md) for measurements and a repeatable comparison protocol. The Python tool is MIT licensed. Basalt and individual models retain their own licenses.
