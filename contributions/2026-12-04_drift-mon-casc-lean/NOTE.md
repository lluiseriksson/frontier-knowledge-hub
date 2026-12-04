# Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts: Constructive Lean 4 Universal Selective-Escalation Savings proving escalating to the expensive model (`cBig > cSmall`) solely on `kDrift < N` drifted queries strictly lowers inference spend `kDrift * cBig + (N - kDrift) * cSmall < N * cBig` by exact savings `(N - kDrift) * (cBig - cSmall)`

- **Original Paper:** William Bird, [arXiv:2612.06122](https://arxiv.org/abs/2612.06122)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`16f2c5054504d0ec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drift_mon_casc.py`](src/verify_drift_mon_casc.py), [`lean/DriftMonCasc.lean`](lean/DriftMonCasc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

William Bird ([arXiv:2612.06122](https://arxiv.org/abs/2612.06122), *Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts*) study Drift Monitor: Calling a Smarter Model Only When a Cheaper Agent Drifts.

## Our Verified Contribution

1. **Universal Selective-Escalation Savings proving escalating to the expensive model (`cBig > cSmall`) solely on `kDrift < N` drifted queries strictly lowers inference spend `kDrift * cBig + (N - kDrift) * cSmall < N * cBig` by exact savings `(N - kDrift) * (cBig - cSmall)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Drift-Monitor Selective Model-Cascade Cost-Savings Identity) (Python `0/0/0`, `16f2c5054504d0ec`):** exact-Q/integer verification.
