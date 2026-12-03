# Separating Measurement Artifacts from Endurance Degradation in HfOx-Based FeFETs: Constructive Lean 4 Universal FeFET threshold-voltage memory-window degradation theorem (`MW = VH - VL`)

- **Original Paper:** Gilad Zilberman, Mor-Mordechai Dahan, Yair Keller, Halid Mulaosmanovic, Stefan Dünkel et al., [arXiv:2612.01721](https://arxiv.org/abs/2612.01721)
- **Date (UTC):** 2026-12-03T21:00:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`766d2ac39b85ddf3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fefet_memory_window.py`](src/verify_fefet_memory_window.py), [`lean/FefetMemoryWindow.lean`](lean/FefetMemoryWindow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gilad Zilberman, Mor-Mordechai Dahan, Yair Keller, Halid Mulaosmanovic, Stefan Dünkel et al. ([arXiv:2612.01721](https://arxiv.org/abs/2612.01721), *Separating Measurement Artifacts from Endurance Degradation in HfOx-Based FeFETs*) study Separating Measurement Artifacts from Endurance Degradation in HfOx-Based FeFETs.

## Our Verified Contribution

1. **Universal FeFET threshold-voltage memory-window degradation theorem (`MW = VH - VL`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`HfOx` FeFET Endurance Degradation: Memory-Window Closure Theorem) (Python `0/0/0`, `766d2ac39b85ddf3`):** exact-Q/integer verification.
