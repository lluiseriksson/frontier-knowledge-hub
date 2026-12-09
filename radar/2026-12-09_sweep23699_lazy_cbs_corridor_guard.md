# Sweep #23699 — Symmetry Reasoning for Lazy Conflict-Based Search in Multi-Agent Path Finding (`arXiv:2612.10429`, Cycle #2578)

- **Date:** 2026-12-09
- **Paper:** *Symmetry Reasoning for Lazy Conflict-Based Search in Multi-Agent Path Finding*, `arXiv:2612.10429` (`Multi-Agent Path Finding, Symmetry Reasoning & Lazy CBS Soundness (cs.AI, cs.MA)`)
- **Contribution:** [#21468 — `contributions/2026-12-09_lazy_cbs_corridor_guard/NOTE.md`](../contributions/2026-12-09_lazy_cbs_corridor_guard/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23604` | **Verifier SHA-256:** `32219209edfebb94ddc87a3a78d884c6b6949c8325209fa0befd1d7def77dd6e`
- **Verification:** **CLEAN PASS** — `python -W error verify_lazy_cbs_corridor_guard.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LazyCbsCorridorGuard.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact corridor disjunctive separation, monotone target guard suffix, and 2D rectangle barrier grid checks
- Formalized 20 Init-only Lean 4.36.0 theorems including corridor_branch1_sep, corridor_branch2_sep, and target_suffix_monotone (ALL_ZERO_BAD)
