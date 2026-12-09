# Müller-Israel-Stewart versus Langevin description of charm-quark transport in an expanding quark-gluon plasma (`arXiv:2612.11028`)

- **Cycle:** `#2316` | **Contrib:** `#19662` | **Sweep:** `#21658`
- **Opportunity ID:** `OPP-2026-12-09-21688`
- **Domain:** `Relativistic Heavy-Ion QGP & MIS Charm Transport (nucl-th, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_mis_charm_shear_bulk.py`](./verify_mis_charm_shear_bulk.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7561201b1a2086488daa3747b3ee376d188581c76fc1c687391863919d7a68aa`
- **Lean 4.36.0 Module:** [`lean/MisCharmShearBulk.lean`](./lean/MisCharmShearBulk.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies MIS charm dissipative stress tensor orthogonal splitting delta M = pi_Q + Pi_Q*I_3 and Frobenius Pythagoras 9*||M||_F^2 = 9*||pi_Q||_F^2 + 3*Tr(M)^2.

- Verified 3 exact-Q 3D dissipative stress tensor decompositions confirming traceless shear orthogonality and Frobenius conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including shearBulk_ortho, totFrob9_pythagoras, and three_bulkSq_le_totFrob9 (ALL_ZERO_BAD)
