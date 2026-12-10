# Sweep #27802 — A Quadratic Bogolyubov Theorem and Quantum Worst-Case to Average-Case Reductions (`arXiv:2612.09000`, Cycle #3121)

- **Date:** 2026-12-10
- **Paper:** *A Quadratic Bogolyubov Theorem and Quantum Worst-Case to Average-Case Reductions*, `arXiv:2612.09000` (`Combinatorics / Complexity / Quantum (math.CO; cs.CC; quant-ph)`)
- **Contribution:** [#25011 — `contributions/2026-12-10_quadratic_bogolyubov_quantum/NOTE.md`](../contributions/2026-12-10_quadratic_bogolyubov_quantum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27707` | **Verifier SHA-256:** `b34a5138a28ed2518c81b9e4cb5c899026308023a6141440dca92230d71a09cb`
- **Verification:** **CLEAN PASS** — `python -W error verify_quadratic_bogolyubov_quantum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuadraticBogolyubovQuantum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact F_2^4 quadratic-form suites confirming x-independence & bilinearity of B_q(u,v), zero 3rd directional difference across all vectors, and bias triangle bound
- Formalized 20 Init-only Lean 4.36.0 theorems including second_diff_sq_bilinear, third_diff_sq_vanishes, and rank_descent_step (ALL_ZERO_BAD)
