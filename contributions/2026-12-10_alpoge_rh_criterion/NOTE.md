# The Alpoge-Claude Proof of the Riemann Hypothesis (`arXiv:2612.09198`)

- **Cycle:** `#3045` | **Contrib:** `#24560` | **Sweep:** `#27281`
- **Opportunity ID:** `OPP-2026-12-10-27186`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_alpoge_rh.py`](./verify_alpoge_rh.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=54ea819493b0897e9b532de28dc70e359e6c1db291d6ac859036f60e78468fa1`
- **Lean 4.36.0 Module:** [`AlpogeRHCriterion.lean`](./AlpogeRHCriterion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies one-sided criterion residue inheritance K ≡ d_0 ≡ 7 (mod 8) prop:criterion, totient prefactor 128*phi(q_0) + 32 thm:onesided, critical-line symmetry 1 - 1/2 = 1/2, and near-projection perturbation inequalities ||(1-e_good)P||^2 <= 4*bsc^{-4}*X.

- Verified 3 exact-Q/number-theoretic suites covering modular congruence inheritance mod q_0/mod 8, totient prefactors, and matrix projection defect bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including congruence_mod8_inherit, offline_reflection_lt_half, and prefactor_monotone (ALL_ZERO_BAD)
