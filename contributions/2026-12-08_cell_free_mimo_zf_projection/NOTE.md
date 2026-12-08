# Scenario-Adaptive Power Allocation for Channel-Charting-Based Secure Cell-Free MIMO (`arXiv:2612.11669`)

- **Cycle:** `#2092` | **Contrib:** `#18758` | **Sweep:** `#20544`
- **Opportunity ID:** `OPP-2026-12-08-20574`
- **Domain:** `Secure Cell-Free MIMO Beamforming & Nullspace Projections (eess.SP)`
- **Python Verifier (`-W error`):** [`verify_cell_free_mimo_zf_projection.py`](./verify_cell_free_mimo_zf_projection.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=62f295a33986cc5ea6645fc38b4ecf5de018178d612543dc29b823042279b8ae`
- **Lean 4.36.0 Module:** [`lean/CellFreeMimoZfProjection.lean`](./lean/CellFreeMimoZfProjection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ZF precoder total transmit power conservation ||W_ZF||_F^2 = P and eavesdropper nullspace projector idempotence P_e^2 = P_e, ||P_e v|| <= ||v||.

- Verified 5 exact-Q right-pseudoinverse MIMO beamformers and 3x3 orthogonal eavesdropper projectors with exact interference nulling H_e P_e = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy2_identity, cauchy2_le, and proj_pythagoras_contraction (ALL_ZERO_BAD)
