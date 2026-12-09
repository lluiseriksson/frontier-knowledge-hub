# Sweep #21172 — Exact magnetically charged black holes in visible-hidden nonlinear electrodynamics with curvature couplings (`arXiv:2612.11131`, Cycle #2275)

- **Date:** 2026-12-08
- **Paper:** *Exact magnetically charged black holes in visible-hidden nonlinear electrodynamics with curvature couplings*, `arXiv:2612.11131` (`Nonlinear Electrodynamics & Magnetically Charged Black Holes (gr-qc)`)
- **Contribution:** [#19211 — `contributions/2026-12-08_visible_hidden_ned_invariant/NOTE.md`](../contributions/2026-12-08_visible_hidden_ned_invariant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21202` | **Verifier SHA-256:** `1643e3d3c90998d63202239ca5048d78261a8c0032cc28947f77fa019b715ad6`
- **Verification:** **CLEAN PASS** — `python -W error verify_visible_hidden_ned_invariant.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VisibleHiddenNedInvariant.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q coupled electromagnetic duality invariant regimes confirming positivity across |alpha| <= 2
- Formalized 20 Init-only Lean 4.36.0 theorems including coupledW_complete_square, coupledW_alpha_neg_two, and coupledW_symm (ALL_ZERO_BAD)
