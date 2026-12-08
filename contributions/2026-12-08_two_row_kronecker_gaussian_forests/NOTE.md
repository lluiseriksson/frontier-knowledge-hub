# Two-Row Kronecker Coefficients via Gaussian Forests (`arXiv:2612.11653`)

- **Cycle:** `#1754` | **Contrib:** `#17925` | **Sweep:** `#19316`
- **Opportunity ID:** `OPP-2026-12-08-19346`
- **Domain:** `Algebraic Combinatorics & Computational Complexity (math.CO, math.RT, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_two_row_kronecker_gaussian_forests.py`](./verify_two_row_kronecker_gaussian_forests.py) — `CHECKS=101`, `OVERALL: ALL PASS`, `CERT_SHA256=3ac1a878ace20489a069a07f9635707bf13e64db07f6c85c6513f2064bce3aac`
- **Lean 4.36.0 Module:** [`lean/TwoRowKroneckerGaussianForests.lean`](./lean/TwoRowKroneckerGaussianForests.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Gives a positive combinatorial rule for two-row Kronecker coefficients g(lambda, mu, (n-k, k)) via centered Gaussian-forest ballot paths and puts two-row Kronecker in #P.

- Verified exact two-variable Pieri expansion across 36 pairs and exact agreement between ballot-path label counts (H_t = n - 2k) and [q^k](1-q) F(q) >= 0
- Checked symmetric unimodality of q-binomial polynomials [n choose k]_q via q-Pascal recurrence and verified S_4 case g((2,2),(2,2),(4-k,k)) = [1, 0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems for ballot parity invariants, nonnegativity under 0<=z<=min(d,H), two-step cancellation, and center symmetry (ALL_ZERO_BAD)
