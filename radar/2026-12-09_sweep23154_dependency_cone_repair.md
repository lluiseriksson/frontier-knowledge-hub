# Sweep #23154 — Errors Have Dependents, Not Successors: Dependency-Preserving Repair for Verifier-Guided LLM Reasoning (`arXiv:2612.10690`, Cycle #2478)

- **Date:** 2026-12-09
- **Paper:** *Errors Have Dependents, Not Successors: Dependency-Preserving Repair for Verifier-Guided LLM Reasoning*, `arXiv:2612.10690` (`Dependency-Preserving LLM Reasoning Splice & Termination Measures (cs.CL, cs.SE)`)
- **Contribution:** [#20983 — `contributions/2026-12-09_dependency_cone_repair/NOTE.md`](../contributions/2026-12-09_dependency_cone_repair/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22680` | **Verifier SHA-256:** `c8379c6ff866c64e20f8db1003696543a5931316f1fb77ed74abb3efedecb239`
- **Verification:** **CLEAN PASS** — `python -W error verify_dependency_cone_repair.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DependencyConeRepair.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact DAG dependency-cone token conservation, culprit footprint soundness, and strict slot-domain termination measure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including token_conservation_exact, rem_measure_strict_drop, and splice_drop_strict (ALL_ZERO_BAD)
