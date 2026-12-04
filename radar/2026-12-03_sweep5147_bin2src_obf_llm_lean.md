# Sweep #5147 — From Binary to Source Code: Measuring LLMs Reverse Engineering Capabilities on Obfuscated Binaries: Constructive Lean 4 Universal Obfuscation-Degradation Bound proving that positive obfuscation penalty `drop >= 1` (`rObf + drop = rClean <= nTot`) strictly reduces recovered source functions `rObf < rClean` and strictly increases failed recoveries `nTot - rClean < nTot - rObf` (`arXiv:2612.05213`)

- **Date (UTC):** 2026-12-04T19:00:36Z
- **Original author(s):** David Schmidt, Patrick Felbauer, Gabriel Gegenhuber, Philip König, Sebastian Raubitzek, Georg Goldenits, Sebastian Schrittwieser ([arXiv:2612.05213](https://arxiv.org/abs/2612.05213))
- **Contribution:** `contributions/2026-12-04_bin2src-obf-llm-lean` (#5001)
- **Verification:** Python `0/0/0` (`f6fdda145ec3f6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Obfuscation-Degradation Bound proving that positive obfuscation penalty `drop >= 1` (`rObf + drop = rClean <= nTot`) strictly reduces recovered source functions `rObf < rClean` and strictly increases failed recoveries `nTot - rClean < nTot - rObf` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Obfuscated Binary-to-Source Reverse-Engineering Accuracy-Degradation Bound) (`0/0/0`):** exact arithmetic audit (`f6fdda145ec3f6ff`).
