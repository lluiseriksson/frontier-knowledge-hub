# Sweep #28844 — Weyl law for the p-width of k-cycles (`arXiv:2612.08553`, Cycle #3273)

- **Date:** 2026-12-10
- **Paper:** *Weyl law for the p-width of k-cycles*, `arXiv:2612.08553` (`Differential Geometry / Geometric Topology (math.DG; math.GT)`)
- **Contribution:** [#25858 — `contributions/2026-12-10_weyl_pwidth_kcycles/NOTE.md`](../contributions/2026-12-10_weyl_pwidth_kcycles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28749` | **Verifier SHA-256:** `fd4e37d8807a22652f76945783c03d64b6af379d88b4cf226e2fc6dbe41fa679`
- **Verification:** **CLEAN PASS** — `python -W error verify_weyl_pwidth_kcycles.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WeylPwidthKcycles.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q geometric-measure Weyl suites confirming scaling exponent complementarity, cubical subcomplex ambient margins, and model simplex volume brackets
- Formalized 20 Init-only Lean 4.36.0 theorems including cubical_embedding_dim_strict, weyl_exponent_complement, and cycle_codimension_pos (ALL_ZERO_BAD)
