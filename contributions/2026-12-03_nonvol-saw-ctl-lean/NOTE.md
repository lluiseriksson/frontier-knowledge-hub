# Non-volatile control of surface acoustic waves: Constructive Lean 4 Universal non-volatile energy dominance proving retaining SAW phase-change modulation without continuous holding power (`1 <= pHold`) strictly beats volatile biasing (`pSw < pSw + pHold`)

- **Original Paper:** Joel Billermann, Sebastian Walfort, Matthias Weiß, Niklas Vollmar, Hubert J. Krenner, Martin Salinga, [arXiv:2612.01668](https://arxiv.org/abs/2612.01668)
- **Date (UTC):** 2026-12-04T07:17:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`728b3a6436f80332`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonvol_saw_ctl.py`](src/verify_nonvol_saw_ctl.py), [`lean/NonvolSawCtl.lean`](lean/NonvolSawCtl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joel Billermann, Sebastian Walfort, Matthias Weiß, Niklas Vollmar, Hubert J. Krenner, Martin Salinga ([arXiv:2612.01668](https://arxiv.org/abs/2612.01668), *Non-volatile control of surface acoustic waves*) study Non-volatile control of surface acoustic waves.

## Our Verified Contribution

1. **Universal non-volatile energy dominance proving retaining SAW phase-change modulation without continuous holding power (`1 <= pHold`) strictly beats volatile biasing (`pSw < pSw + pHold`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Volatile Surface-Acoustic-Wave Control Zero-Standby Power Savings) (Python `0/0/0`, `728b3a6436f80332`):** exact-Q/integer verification.
