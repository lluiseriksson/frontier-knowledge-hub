# Sweep #25178 — Reduction and superselection of General Relativity on a null surface with boundary (`arXiv:2612.10036`, Cycle #2722)

- **Date:** 2026-12-09
- **Paper:** *Reduction and superselection of General Relativity on a null surface with boundary*, `arXiv:2612.10036` (`Mathematical Physics & Symplectic Geometry, Null-Surface General Relativity (math-ph, gr-qc, math.SG)`)
- **Contribution:** [#22742 — `contributions/2026-12-09_null_surface_gr_superselection/NOTE.md`](../contributions/2026-12-09_null_surface_gr_superselection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25083` | **Verifier SHA-256:** `aaec71da09c395fa600128c47264027545a2bbb86e8356f7c553c84a40ff9aaa`
- **Verification:** **CLEAN PASS** — `python -W error verify_null_surface_gr.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NullSurfaceGrSuperselection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3 polarization flux values (c=0, 1/2, 1), charge additivity/kernel vanishing, and skew pairing
- Formalized 20 Init-only Lean 4.36.0 theorems including presymp4_gauge_rebalance, chargeVal_additive, and skew2_antisymm (ALL_ZERO_BAD)
