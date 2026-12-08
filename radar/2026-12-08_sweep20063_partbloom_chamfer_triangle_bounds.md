# Sweep #20063 — PartBloom: Structure First, Detail Blooms (`arXiv:2612.11570`, Cycle #2056)

- **Date:** 2026-12-08
- **Paper:** *PartBloom: Structure First, Detail Blooms*, `arXiv:2612.11570` (`3D Part-Level Geometry & Chamfer Metrics (cs.CV)`)
- **Contribution:** [#18567 — `contributions/2026-12-08_partbloom_chamfer_triangle_bounds/NOTE.md`](../contributions/2026-12-08_partbloom_chamfer_triangle_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20093` | **Verifier SHA-256:** `44d42173e0a713f9f9f1002512d05c71f4021d51967b78b88e30d1d4b79bb83c`
- **Verification:** **CLEAN PASS** — `python -W error verify_partbloom_chamfer_triangle_bounds.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PartbloomChamferTriangleBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q bidirectional Chamfer evaluations, identical-pointset zeros, and forward/backward distance lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including cdPair_symm, cdPair_nonneg, and cdPair_zero_self (ALL_ZERO_BAD)
