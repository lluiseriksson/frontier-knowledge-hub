# A Quadratic Bogolyubov Theorem and Quantum Worst-Case to Average-Case Reductions (`arXiv:2612.09000`)

- **Cycle:** `#3121` | **Contrib:** `#25011` | **Sweep:** `#27802`
- **Opportunity ID:** `OPP-2026-12-10-27707`
- **Domain:** `Combinatorics / Complexity / Quantum (math.CO; cs.CC; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quadratic_bogolyubov_quantum.py`](./verify_quadratic_bogolyubov_quantum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b34a5138a28ed2518c81b9e4cb5c899026308023a6141440dca92230d71a09cb`
- **Lean 4.36.0 Module:** [`QuadraticBogolyubovQuantum.lean`](./QuadraticBogolyubovQuantum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies polarized bilinear form independence and F_2-linearity eq:bilinear_def, vanishing 3rd directional finite difference eq:quad, and Walsh bias lower bound eq 27.

- Verified 3 exact F_2^4 quadratic-form suites confirming x-independence & bilinearity of B_q(u,v), zero 3rd directional difference across all vectors, and bias triangle bound
- Formalized 20 Init-only Lean 4.36.0 theorems including second_diff_sq_bilinear, third_diff_sq_vanishes, and rank_descent_step (ALL_ZERO_BAD)
