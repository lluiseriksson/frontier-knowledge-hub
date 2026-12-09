# JAM: A Joint-Embedding Predictive Action Model for Visual Robot Control (`arXiv:2612.10944`)

- **Cycle:** `#2347` | **Contrib:** `#20083` | **Sweep:** `#22134`
- **Opportunity ID:** `OPP-2026-12-09-22164`
- **Domain:** `Joint-Embedding Predictive Action Models for Visual Control (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_jam_latent_reg_bound.py`](./verify_jam_latent_reg_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fd9c31b9d50f72d2b788951c25379363d79079582397cc1e2f32878027c59ab8`
- **Lean 4.36.0 Module:** [`lean/JamLatentRegBound.lean`](./lean/JamLatentRegBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies JAM isotropic-Gaussian latent regularization nonnegativity isoReg = mu^2 + (sig - 1)^2 = 0 iff (mu=0, sig=1) and shape-weight objective monotonicity.

- Verified 3 exact-Q JAM latent regularization and joint-objective bounds confirming collapse-avoidance zero characterization
- Formalized 20 Init-only Lean 4.36.0 theorems including isoReg_zero_iff, isoReg_sig_symm, and jamObj_mono_shape (ALL_ZERO_BAD)
