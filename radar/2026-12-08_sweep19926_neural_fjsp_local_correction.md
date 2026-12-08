# Sweep #19926 — Local Correction Mitigates Neural Constructive Suboptimality in Flexible Job-Shop Scheduling (`arXiv:2612.11039`, Cycle #1919)

- **Date:** 2026-12-08
- **Paper:** *Local Correction Mitigates Neural Constructive Suboptimality in Flexible Job-Shop Scheduling*, `arXiv:2612.11039` (`Combinatorial Optimization & Neural Scheduling (math.OC)`)
- **Contribution:** [#18430 — `contributions/2026-12-08_neural_fjsp_local_correction/NOTE.md`](../contributions/2026-12-08_neural_fjsp_local_correction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19956` | **Verifier SHA-256:** `e790d9f5ffdc3cd005d25821fb54b564b70192051d92476d791e0ab9437053ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_neural_fjsp_local_correction.py` -> `CHECKS=279`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeuralFjspLocalCorrection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 279 exact-Q checks for logistic bound 1/4 - q(1-q) = (q-1/2)^2, antisymmetric H_rat strict monotonicity, rational Gibbs conservation, and kappa_dec = (d_2/2)(1-xi_bar)
- Formalized 20 Init-only Lean 4.36.0 theorems establishing logistic_max_identity, odds_strict_mono, PIPS drift balance, and threshold separation (ALL_ZERO_BAD)
