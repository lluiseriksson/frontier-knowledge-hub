# TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall: Constructive Lean 4 Universal analog-layout DRC minimum-spacing theorem (`x1 + w + smin <= x2`)

- **Original Paper:** Kentaro Yoshioka, [arXiv:2612.03056](https://arxiv.org/abs/2612.03056)
- **Date (UTC):** 2026-12-03T22:41:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b367068dfeead5e2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tsumiki_ic_drc.py`](src/verify_tsumiki_ic_drc.py), [`lean/TsumikiIcDrc.lean`](lean/TsumikiIcDrc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kentaro Yoshioka ([arXiv:2612.03056](https://arxiv.org/abs/2612.03056), *TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall*) study TSUMIKI: Local Open-Weight LLMs for Analog IC Layout Behind the Foundry Firewall.

## Our Verified Contribution

1. **Universal analog-layout DRC minimum-spacing theorem (`x1 + w + smin <= x2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`TSUMIKI` Analog IC Layout Compiler (`SKY130`): Minimum-Spacing DRC Invariant) (Python `0/0/0`, `b367068dfeead5e2`):** exact-Q/integer verification.
