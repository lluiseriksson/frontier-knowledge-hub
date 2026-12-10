# Sweep #25235 — Orthogonal Expansion of Hadamard Fractional Brownian Motion and Its Continuous-Time Simulation (`arXiv:2612.09912`, Cycle #2779)

- **Date:** 2026-12-09
- **Paper:** *Orthogonal Expansion of Hadamard Fractional Brownian Motion and Its Continuous-Time Simulation*, `arXiv:2612.09912` (`Stochastic Processes & Numerical Analysis, Hadamard Fractional Brownian Motion (math.PR)`)
- **Contribution:** [#22799 — `contributions/2026-12-09_hadamard_fbm_orthogonal_expansion/NOTE.md`](../contributions/2026-12-09_hadamard_fbm_orthogonal_expansion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25140` | **Verifier SHA-256:** `62a167c70b9d3b00d676cebabc393bb60e9137279c6a976f50672ee3dd8c152c`
- **Verification:** **CLEAN PASS** — `python -W error verify_hadamard_fbm_expansion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HadamardFBMExpansion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering degree-0..4 shifted Legendre orthogonality, alpha-independent kernel norm-square (9/8), and Parseval tail 3/143
- Formalized 20 Init-only Lean 4.36.0 theorems including shiftedLeg2_refl, shiftedLeg2_alt_form, and volterraGap_antitone (ALL_ZERO_BAD)
