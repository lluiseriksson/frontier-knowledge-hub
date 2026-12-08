# Sweep #18697 — Optimal-Path Consistency & LCA Contrastive Node Selection in MILP BnB (`arXiv:2612.09777`, Cycle #1580)

- **Date:** 2026-12-08
- **Paper:** *Learning to Select Nodes in Branch-and-Bound via Tree-Aware Contrastive Learning*, `arXiv:2612.09777` (`Combinatorial Optimization, MILP & Contrastive Search (cs.LG, math.OC)`)
- **Contribution:** [#17430 — `contributions/2026-12-08_treecl_bnb_node_selection/NOTE.md`](../contributions/2026-12-08_treecl_bnb_node_selection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18727` | **Lemma ID:** `LEM-2026-12-08-333316939`
- **Verification:** **CLEAN PASS** — python -W error verify_treecl_bnb_node_selection.py -> CHECKS=101/101, OVERALL: ALL PASS; lean -DwarningAsError=true TreeclBnbNodeSelection.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `44db01b68117463ed0caf67c09d635092c9d4b64e15d3e75f28696b2828b058d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Optimal-Path Consistency (OPC) across explicit BnB hyperbox trees guaranteeing ancestor containment of reference optimum x*
Exact lowest-common-ancestor (LCA) uniqueness and |V_t| - 1 triplet anchoring plus exact antisymmetric rational SCIP NODECOMP algebra
Exact rational margin derivative d(log(1 + exp(-Delta/tau)))/dDelta < 0 convexity and 10%/90% branching-sequence augmentation scaling
