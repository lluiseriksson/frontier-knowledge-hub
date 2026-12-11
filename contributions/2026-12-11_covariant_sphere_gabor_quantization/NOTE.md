# Gabor transform on the two-sphere: covariant positive quantization and optimal windows (`arXiv:2612.17140`)

- **Cycle:** `#3589` | **Contrib:** `#27704` | **Sweep:** `#30940`
- **Opportunity ID:** `OPP-2026-12-11-30400`
- **Domain:** `Quantum Physics (quant-ph); Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_covariant_sphere_gabor_quantization.py`](./verify_covariant_sphere_gabor_quantization.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f3adc75bdaaa4d5b5326221c034f3dfbeb1b16e2143d0d9b95f7e274eab5759e`
- **Lean 4.36.0 Module:** [`CovariantSphereGaborQuantization.lean`](./CovariantSphereGaborQuantization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SO(3)-covariant Parseval Gabor quantization on S^2 (eq:tracescalar, eq:cocycle, eq:character): harmonic shell degeneracy 2*l + 1 with sum_{l<=10} = 121, zero-mean symmetric m-weights, and 1.45% (29/2000) vMF proximity to pendulum optimum.

- Verified 3 exact-Q spherical-quantization suites confirming (L+1)^2 shell completeness, SO(2) stabilizer norm = 1, and 29/2000 Legendre-Fenchel vMF gap
- Formalized 20 Init-only Lean 4.36.0 theorems including spherical_shell_m_count, vmf_optimality_gap_29_2000, and l10_shell_total_dim_121 (ALL_ZERO_BAD)
