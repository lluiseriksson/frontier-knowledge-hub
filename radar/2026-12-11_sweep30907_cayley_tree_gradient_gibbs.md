# Sweep #30907 — Height-periodic gradient Gibbs measures for random homomorphisms on Cayley trees (`arXiv:2612.17217`, Cycle #3556)

- **Date:** 2026-12-11
- **Paper:** *Height-periodic gradient Gibbs measures for random homomorphisms on Cayley trees*, `arXiv:2612.17217` (`Probability (math.PR); Mathematical Physics (math-ph)`)
- **Contribution:** [#27671 — `contributions/2026-12-11_cayley_tree_gradient_gibbs/NOTE.md`](../contributions/2026-12-11_cayley_tree_gradient_gibbs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30367` | **Verifier SHA-256:** `080a3b5929ce1ad359aaab42414060637442a97dbc9e933713d3012aa249b8ec`
- **Verification:** **CLEAN PASS** — `python -W error verify_cayley_tree_gradient_gibbs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CayleyTreeGradientGibbs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gibbs-measure suites confirming period-2 uniqueness factorization, period-5 fixed-point equations, and reduced reflection zeros
- Formalized 20 Init-only Lean 4.36.0 theorems including sym_class_reduced_diff_two_zero, cayley_tree_total_degree_ge_three, and theta_normalization_sum_pos (ALL_ZERO_BAD)
