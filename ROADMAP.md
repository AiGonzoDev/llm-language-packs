# LLM Language Packs

The goal is to help people choose a draft list for their model, language and workload, then measure whether it helps.

## Available today

- [Static D and C profiles](BIAS.md) with [128K localization and coding results](BIAS-BENCH.md) for 11 languages.

- [19 presets for two model packs](README.md), with setup guides in nine languages.
- [A generator](GUIDE.md) that combines scripts, ranks tokens from local samples and checks coverage on separate text.
- [A test runner](TESTING.md) and [results by language and task](BENCHMARKS.md), including exact reply comparisons.

## Native Qwen4 support

[PR #2177](https://github.com/jesdga95/basalt/pull/2177) merged support for loading an external Qwen4 list. [Issue #2920](https://github.com/jesdga95/basalt/issues/2920) proposes generating one. These are separate capabilities.

For each supported model and release, we plan to verify the loader, active rows and output hashes before recommending a native command. If the upstream generator covers the same use cases, we plan to use it for new presets and keep the copy helper for older versions.

## Planned experiments

1. **Workload packs.** Compare language-only presets with lists tuned for programming, analytics, business writing and translation on independent prompts.
2. **Mixed languages.** Test Russian, English and Python together, measuring each language separately to expose regressions.
3. **Automatic tuning.** Sweep shortlist sizes locally. Recommend the smallest list that performs consistently well on held-out requests and passes output checks.
4. **Community benchmarks.** Group submissions by model revision, engine build, GPU, power limit and expert placement. Publish repeated measurements and include slowdowns. Keep private prompts and answers local.

These are planned features. The Basalt [results](BENCHMARKS.md) cover one RTX 5090 at 425 W.
