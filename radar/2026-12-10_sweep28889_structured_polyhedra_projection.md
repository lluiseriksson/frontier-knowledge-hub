# Sweep #28889 — Efficient Projection onto the Intersection of Structured Polyhedra and a Hyperplane (`arXiv:2612.08427`, Cycle #3318)

- **Date:** 2026-12-10
- **Paper:** *Efficient Projection onto the Intersection of Structured Polyhedra and a Hyperplane*, `arXiv:2612.08427` (`Optimization and Control (math.OC)`)
- **Contribution:** [#25903 — `contributions/2026-12-10_structured_polyhedra_projection/NOTE.md`](../contributions/2026-12-10_structured_polyhedra_projection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28794` | **Verifier SHA-256:** `6a47b5462dabce027b2723e219886d35c8339b0fef25609750585a0d1de8fa30`
- **Verification:** **CLEAN PASS** — `python -W error verify_structured_polyhedra_projection.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StructuredPolyhedraProjection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q convex-projection suites confirming dual root theta*=4/5, monotone bracket halving [3/4, 7/8], and Hoffman error gap 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems including bracket_monotone_shrink, bisection_root_inside, and isotonic_chain_step (ALL_ZERO_BAD)
