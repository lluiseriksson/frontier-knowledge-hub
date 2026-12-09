# Sweep #22681 — Fractional Hall conductance in quantum spin systems (`arXiv:2612.10740`, Cycle #2449)

- **Date:** 2026-12-09
- **Paper:** *Fractional Hall conductance in quantum spin systems*, `arXiv:2612.10740` (`Quantum Spin Fractional Hall Conductance & Spectral Gaps (math-ph)`)
- **Contribution:** [#20575 — `contributions/2026-12-09_fractional_hall_spectral_gap/NOTE.md`](../contributions/2026-12-09_fractional_hall_spectral_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22271` | **Verifier SHA-256:** `92277f74de805eb59f3949f886474126d650075f2cfa857419f4cf4651cd8fd7`
- **Verification:** **CLEAN PASS** — `python -W error verify_fractional_hall_spectral_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FractionalHallSpectralGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spectral gap variance inequality, Hall charge conservation, and rational fractional Chern lattice checks
- Formalized 20 Init-only Lean 4.36.0 theorems including var_num2_lagrange, var_num2_nonneg, and site_active_symm (ALL_ZERO_BAD)
