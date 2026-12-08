# Sweep #20544 — Scenario-Adaptive Power Allocation for Channel-Charting-Based Secure Cell-Free MIMO (`arXiv:2612.11669`, Cycle #2092)

- **Date:** 2026-12-08
- **Paper:** *Scenario-Adaptive Power Allocation for Channel-Charting-Based Secure Cell-Free MIMO*, `arXiv:2612.11669` (`Secure Cell-Free MIMO Beamforming & Nullspace Projections (eess.SP)`)
- **Contribution:** [#18758 — `contributions/2026-12-08_cell_free_mimo_zf_projection/NOTE.md`](../contributions/2026-12-08_cell_free_mimo_zf_projection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20574` | **Verifier SHA-256:** `62f295a33986cc5ea6645fc38b4ecf5de018178d612543dc29b823042279b8ae`
- **Verification:** **CLEAN PASS** — `python -W error verify_cell_free_mimo_zf_projection.py` -> `CHECKS=5`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CellFreeMimoZfProjection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 5 exact-Q right-pseudoinverse MIMO beamformers and 3x3 orthogonal eavesdropper projectors with exact interference nulling H_e P_e = 0
- Formalized 20 Init-only Lean 4.36.0 theorems including cauchy2_identity, cauchy2_le, and proj_pythagoras_contraction (ALL_ZERO_BAD)
