# SteelYourHeart: Catching LLMs Taking Shortcuts in Vulnerability Detection: Constructive Lean 4 Universal Shortcut-Inflation Decomposition proving that when semantics-preserving code transformations drop apparent detection accuracy by `gap >= 1` (`nSem + gap = nApp <= nTot`), true semantic vulnerability detection strictly trails surface accuracy `nSem < nApp ∧ nApp - nSem = gap`

- **Original Paper:** Run Hao, Zhuoran Tan, [arXiv:2612.05531](https://arxiv.org/abs/2612.05531)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4a71017ac1c0170`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_steelyourheart.py`](src/verify_steelyourheart.py), [`lean/Steelyourheart.lean`](lean/Steelyourheart.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Run Hao, Zhuoran Tan ([arXiv:2612.05531](https://arxiv.org/abs/2612.05531), *SteelYourHeart: Catching LLMs Taking Shortcuts in Vulnerability Detection*) study SteelYourHeart: Catching LLMs Taking Shortcuts in Vulnerability Detection.

## Our Verified Contribution

1. **Universal Shortcut-Inflation Decomposition proving that when semantics-preserving code transformations drop apparent detection accuracy by `gap >= 1` (`nSem + gap = nApp <= nTot`), true semantic vulnerability detection strictly trails surface accuracy `nSem < nApp ∧ nApp - nSem = gap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SteelYourHeart Vulnerability-Detection Shortcut-Reliance Inflation Bound) (Python `0/0/0`, `b4a71017ac1c0170`):** exact-Q/integer verification.
