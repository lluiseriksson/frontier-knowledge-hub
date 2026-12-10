# Sweep #25724 — On the late-time behavior of the non-tilted massless Einstein--Vlasov system in Bianchi type VI_0 cosmologies (`arXiv:2612.09826`, Cycle #2823)

- **Date:** 2026-12-10
- **Paper:** *On the late-time behavior of the non-tilted massless Einstein--Vlasov system in Bianchi type VI_0 cosmologies*, `arXiv:2612.09826` (`Mathematical General Relativity & Cosmology, Bianchi VI_0 Einstein-Vlasov (gr-qc, math.AP)`)
- **Contribution:** [#23213 — `contributions/2026-12-10_bianchi_vi0_massless_einstein_vlasov/NOTE.md`](../contributions/2026-12-10_bianchi_vi0_massless_einstein_vlasov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25629` | **Verifier SHA-256:** `f6ec0f28dc4e55c9383f0f82562948f62ed75e603300b745b34f166cf0be9a07`
- **Verification:** **CLEAN PASS** — `python -W error verify_bianchi_vi0_vlasov.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EinsteinVlasovVI0.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3^4 Bianchi VI_0 Jacobi & Class A traces, traceless shear sum-of-squares identity, and massless Vlasov stress-energy trace
- Formalized 20 Init-only Lean 4.36.0 theorems including traceless_shear_sq_identity, hamilton_constraint_nonneg, and null_cone_momentum_pos (ALL_ZERO_BAD)
