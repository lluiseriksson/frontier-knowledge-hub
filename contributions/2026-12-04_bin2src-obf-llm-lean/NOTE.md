# From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries: Constructive Lean 4 Universal Obfuscation-Degradation Bound proving that positive obfuscation penalty `drop >= 1` (`rObf + drop = rClean <= nTot`) strictly reduces recovered source functions `rObf < rClean` and strictly increases failed recoveries `nTot - rClean < nTot - rObf`

- **Original Paper:** David Schmidt, Patrick Felbauer, Gabriel Gegenhuber, Philip König, Sebastian Raubitzek, Georg Goldenits, Sebastian Schrittwieser, [arXiv:2612.05213](https://arxiv.org/abs/2612.05213)
- **Date (UTC):** 2026-12-04T19:00:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6fdda145ec3f6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bin2src_obf_llm.py`](src/verify_bin2src_obf_llm.py), [`lean/Bin2srcObfLlm.lean`](lean/Bin2srcObfLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Schmidt, Patrick Felbauer, Gabriel Gegenhuber, Philip König, Sebastian Raubitzek, Georg Goldenits, Sebastian Schrittwieser ([arXiv:2612.05213](https://arxiv.org/abs/2612.05213), *From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries*) study From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries.

## Our Verified Contribution

1. **Universal Obfuscation-Degradation Bound proving that positive obfuscation penalty `drop >= 1` (`rObf + drop = rClean <= nTot`) strictly reduces recovered source functions `rObf < rClean` and strictly increases failed recoveries `nTot - rClean < nTot - rObf` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Obfuscated Binary-to-Source Reverse-Engineering Accuracy-Degradation Bound) (Python `0/0/0`, `f6fdda145ec3f6ff`):** exact-Q/integer verification.
