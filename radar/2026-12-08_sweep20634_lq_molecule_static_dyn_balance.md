# Sweep #20634 — LQ-Molecule: Modeling all-atom biomolecular dynamics (`arXiv:2612.11317`, Cycle #2182)

- **Date:** 2026-12-08
- **Paper:** *LQ-Molecule: Modeling all-atom biomolecular dynamics*, `arXiv:2612.11317` (`All-Atom Biomolecular Dynamics & Weighted Multitask Objectives (q-bio.BM)`)
- **Contribution:** [#18848 — `contributions/2026-12-08_lq_molecule_static_dyn_balance/NOTE.md`](../contributions/2026-12-08_lq_molecule_static_dyn_balance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20664` | **Verifier SHA-256:** `7cb0303a0aaa71e1138093062b5ec55db3f9ba227881b1fe87cf5ebbe3622625`
- **Verification:** **CLEAN PASS** — `python -W error verify_lq_molecule_static_dyn_balance.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LqMoleculeStaticDynBalance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q biomolecular multitask objectives and RMS-scaled residual dynamic embeddings
- Formalized 20 Init-only Lean 4.36.0 theorems including lqLoss_ge_edm, lqLoss_scale_weights, and rmsGate_zero_alpha (ALL_ZERO_BAD)
