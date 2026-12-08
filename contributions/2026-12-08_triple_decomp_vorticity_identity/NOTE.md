# A New Triple Decomposition Formula for the Viscous Dissipation Rate of Fluid Motion (`arXiv:2612.11159`)

- **Cycle:** `#2260` | **Contrib:** `#19196` | **Sweep:** `#21157`
- **Opportunity ID:** `OPP-2026-12-08-21187`
- **Domain:** `Viscous Fluid Dissipation & Triple Vorticity Decomposition (physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_triple_decomp_vorticity_identity.py`](./verify_triple_decomp_vorticity_identity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=488290908570da23bc695ccc92b0cd38f69aa2008aa36cc67b911b3322ac5275`
- **Lean 4.36.0 Module:** [`lean/TripleDecompVorticityIdentity.lean`](./lean/TripleDecompVorticityIdentity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Chen-Yao vorticity triple decomposition omega_3 = 2 psi^+ + gamma^+ = 2 psi^- + gamma^-, Vieta product Delta, and shear discriminant omega_3^2 - Delta = gamma^2.

- Verified 3 exact-Q vorticity/shear triple decomposition regimes confirming dual chiral representation and Vieta discriminant
- Formalized 20 Init-only Lean 4.36.0 theorems including disc_eq_gamma_sq, psiSum_eq_vortZ, and deltaDet_le_vortSq (ALL_ZERO_BAD)
