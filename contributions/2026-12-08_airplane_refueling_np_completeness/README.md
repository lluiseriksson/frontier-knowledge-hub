# Research Pack: arXiv:2612.10978 (`AirplaneRefuelingNpCompleteness`)

- **Paper:** `arXiv:2612.10978` (`cs.DS`)
- **Title:** NP-Completeness of the Airplane Refueling Problem
- **Authors:** Tobias Harks
- **Sweep / Cycle:** `SW=19932` / `Cycle #1925` / `OPP-2026-12-08-19962`

## Summary of Exact-Q & Constructive Lean Content
We formalize the exact combinatorial and permutation-invariant polynomial identities at the heart of Tobias Harks's NP-completeness proof for the Airplane Refueling Problem (and Shifted Reciprocal Sum): exhaustive prefix completion identities $z_j(\pi) = s_j(\pi) + c_j$, exact order-invariance of first and second schedule moments $\sum_j c_j s_j(\pi) = \frac{1}{2}(W^2 - \sum c_j^2)$ and $\sum_j c_j s_j(\pi) z_j(\pi) = \frac{1}{3}(W^3 - \sum c_j^3)$, exact third-order Partition energy expansion $4 \sum_j c_j s_j(\pi) z_j(\pi)^2 = W^4 - \sum c_j^4 + 2 \sum c_j^2 s_j(\pi)^2$, and rational range summation $\sum_{i=1}^n \frac{v_{\omega(i)}}{\Gamma_i}$ across exact $S_n$ permutations in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_airplane_refueling_np_completeness.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/AirplaneRefuelingNpCompleteness.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
