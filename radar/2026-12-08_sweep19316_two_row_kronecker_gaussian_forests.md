# Sweep #19316 — Two-Row Kronecker Coefficients via Gaussian Forests (`arXiv:2612.11653`, Cycle #1754)

- **Date:** 2026-12-08
- **Paper:** *Two-Row Kronecker Coefficients via Gaussian Forests*, `arXiv:2612.11653` (`Algebraic Combinatorics & Computational Complexity (math.CO, math.RT, cs.CC)`)
- **Contribution:** [#17925 — `contributions/2026-12-08_two_row_kronecker_gaussian_forests/NOTE.md`](../contributions/2026-12-08_two_row_kronecker_gaussian_forests/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19346` | **Verifier SHA-256:** `3ac1a878ace20489a069a07f9635707bf13e64db07f6c85c6513f2064bce3aac`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_row_kronecker_gaussian_forests.py` -> `CHECKS=101`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoRowKroneckerGaussianForests.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact two-variable Pieri expansion across 36 pairs and exact agreement between ballot-path label counts (H_t = n - 2k) and [q^k](1-q) F(q) >= 0
- Checked symmetric unimodality of q-binomial polynomials [n choose k]_q via q-Pascal recurrence and verified S_4 case g((2,2),(2,2),(4-k,k)) = [1, 0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems for ballot parity invariants, nonnegativity under 0<=z<=min(d,H), two-step cancellation, and center symmetry (ALL_ZERO_BAD)
