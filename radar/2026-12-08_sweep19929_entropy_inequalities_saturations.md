# Sweep #19929 — Entropy Inequalities and Saturations (`arXiv:2612.11014`, Cycle #1922)

- **Date:** 2026-12-08
- **Paper:** *Entropy Inequalities and Saturations*, `arXiv:2612.11014` (`Quantum Information & Entropy Inequalities (quant-ph)`)
- **Contribution:** [#18433 — `contributions/2026-12-08_entropy_inequalities_saturations/NOTE.md`](../contributions/2026-12-08_entropy_inequalities_saturations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19959` | **Verifier SHA-256:** `01dec64e0559889fa0f2a0b67bfe2c6b6fb97fbe2261e24b57dac210f635556b`
- **Verification:** **CLEAN PASS** — `python -W error verify_entropy_inequalities_saturations.py` -> `CHECKS=191`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EntropyInequalitiesSaturations.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 191 exact-Q checks for folded modulus c <= 1/2, power prefactors (1-1/v)^v, and rational atanh-bracketed Klein and Pinsker inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems proving foldedModulus_symmetry, absDiff triangle inequality, Araki-Lieb triangle closure, and Pinsker positivity (ALL_ZERO_BAD)
