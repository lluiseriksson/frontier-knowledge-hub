# LQ-Molecule: Modeling all-atom biomolecular dynamics (`arXiv:2612.11317`)

- **Cycle:** `#2182` | **Contrib:** `#18848` | **Sweep:** `#20634`
- **Opportunity ID:** `OPP-2026-12-08-20664`
- **Domain:** `All-Atom Biomolecular Dynamics & Weighted Multitask Objectives (q-bio.BM)`
- **Python Verifier (`-W error`):** [`verify_lq_molecule_static_dyn_balance.py`](./verify_lq_molecule_static_dyn_balance.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=7cb0303a0aaa71e1138093062b5ec55db3f9ba227881b1fe87cf5ebbe3622625`
- **Lean 4.36.0 Module:** [`lean/LqMoleculeStaticDynBalance.lean`](./lean/LqMoleculeStaticDynBalance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multi-term molecular dynamics loss dominance L_total >= w_EDM L_EDM and RMS-matched dynamic gate preservation at alpha_z = 0.

- Verified 2 exact-Q biomolecular multitask objectives and RMS-scaled residual dynamic embeddings
- Formalized 20 Init-only Lean 4.36.0 theorems including lqLoss_ge_edm, lqLoss_scale_weights, and rmsGate_zero_alpha (ALL_ZERO_BAD)
