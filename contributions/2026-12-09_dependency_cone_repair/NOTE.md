# Errors Have Dependents, Not Successors: Dependency-Preserving Repair for Verifier-Guided LLM Reasoning (`arXiv:2612.10690`)

- **Cycle:** `#2478` | **Contrib:** `#20983` | **Sweep:** `#23154`
- **Opportunity ID:** `OPP-2026-12-09-22680`
- **Domain:** `Dependency-Preserving LLM Reasoning Splice & Termination Measures (cs.CL, cs.SE)`
- **Python Verifier (`-W error`):** [`verify_dependency_cone_repair.py`](./verify_dependency_cone_repair.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c8379c6ff866c64e20f8db1003696543a5931316f1fb77ed74abb3efedecb239`
- **Lean 4.36.0 Module:** [`lean/DependencyConeRepair.lean`](./lean/DependencyConeRepair.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DAG culprit-cone token conservation W(s') + W(cone_s(c)) = W(s), strict termination rank decay, and footprint soundness.

- Verified 3 exact DAG dependency-cone token conservation, culprit footprint soundness, and strict slot-domain termination measure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including token_conservation_exact, rem_measure_strict_drop, and splice_drop_strict (ALL_ZERO_BAD)
