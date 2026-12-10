# On the late-time behavior of the non-tilted massless Einstein--Vlasov system in Bianchi type VI_0 cosmologies (`arXiv:2612.09826`)

- **Cycle:** `#2823` | **Contrib:** `#23213` | **Sweep:** `#25724`
- **Opportunity ID:** `OPP-2026-12-10-25629`
- **Domain:** `Mathematical General Relativity & Cosmology, Bianchi VI_0 Einstein-Vlasov (gr-qc, math.AP)`
- **Python Verifier (`-W error`):** [`verify_bianchi_vi0_vlasov.py`](./verify_bianchi_vi0_vlasov.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f6ec0f28dc4e55c9383f0f82562948f62ed75e603300b745b34f166cf0be9a07`
- **Lean 4.36.0 Module:** [`lean/EinsteinVlasovVI0.lean`](./lean/EinsteinVlasovVI0.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 81-tensor Bianchi VI_0 Lie Jacobi identity (0 violations, Class A traces [0,0,0]), Collins radiation q=1 / H^{-1} rate 2 & shear^2=1/6, and null trace T^mu_mu=0.

- Verified 3 exact-Q suites covering 3^4 Bianchi VI_0 Jacobi & Class A traces, traceless shear sum-of-squares identity, and massless Vlasov stress-energy trace
- Formalized 20 Init-only Lean 4.36.0 theorems including traceless_shear_sq_identity, hamilton_constraint_nonneg, and null_cone_momentum_pos (ALL_ZERO_BAD)
