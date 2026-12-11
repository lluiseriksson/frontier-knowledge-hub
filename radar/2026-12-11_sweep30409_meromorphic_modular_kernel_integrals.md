# Sweep #30409 — Integral of meromorphic modular forms via a two-variable kernel (`arXiv:2612.17278`, Cycle #3503)

- **Date:** 2026-12-11
- **Paper:** *Integral of meromorphic modular forms via a two-variable kernel*, `arXiv:2612.17278` (`Number Theory (math.NT)`)
- **Contribution:** [#27258 — `contributions/2026-12-11_meromorphic_modular_kernel_integrals/NOTE.md`](../contributions/2026-12-11_meromorphic_modular_kernel_integrals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30314` | **Verifier SHA-256:** `00de5b9e3f9bd081089991d8e7865f559e0d1a177e80b1063732c4c0d4f69ce6`
- **Verification:** **CLEAN PASS** — `python -W error verify_meromorphic_modular_kernel_integrals.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MeromorphicModularKernelIntegrals.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q modular-forms suites confirming [L, R] = -H kernel identity, factorial divisibility in lem:non_central/thm:raising_int, and CM cube identities
- Formalized 20 Init-only Lean 4.36.0 theorems including sl2_kernel_commutator, lowest_weight_step_sum, and cm_27000_eight_times_3375 (ALL_ZERO_BAD)
