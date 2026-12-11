# Integral of meromorphic modular forms via a two-variable kernel (`arXiv:2612.17278`)

- **Cycle:** `#3503` | **Contrib:** `#27258` | **Sweep:** `#30409`
- **Opportunity ID:** `OPP-2026-12-11-30314`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_meromorphic_modular_kernel_integrals.py`](./verify_meromorphic_modular_kernel_integrals.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=00de5b9e3f9bd081089991d8e7865f559e0d1a177e80b1063732c4c0d4f69ce6`
- **Lean 4.36.0 Module:** [`MeromorphicModularKernelIntegrals.lean`](./MeromorphicModularKernelIntegrals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sl_2 Maass raising/lowering kernel commutator [L, R] = -H & lowest-weight induction L R^r f = -r(w+r-1) R^{r-1} f (lem:lowest-weight), CM j-invariants (1728 = 12^3, 3375 = 15^3, 27000 = 30^3), and exact Dirichlet L-value rational prefactors {5/32, 10/27, 7/4, 90}.

- Verified 3 exact-Q modular-forms suites confirming [L, R] = -H kernel identity, factorial divisibility in lem:non_central/thm:raising_int, and CM cube identities
- Formalized 20 Init-only Lean 4.36.0 theorems including sl2_kernel_commutator, lowest_weight_step_sum, and cm_27000_eight_times_3375 (ALL_ZERO_BAD)
