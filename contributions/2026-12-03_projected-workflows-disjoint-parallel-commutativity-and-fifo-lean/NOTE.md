# Deadlock-Free Parallel Regions for Projected Workflows: Constructive Lean 4 Lifeline Locality, Disjoint Parallel Commutativity, FIFO Balance & Payload Matching

- **Original Paper:** Benedikt Bollig, [arXiv:2612.01334](https://arxiv.org/abs/2612.01334)
- **Date (UTC):** 2026-12-03T01:47:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a639ca234f25876c`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `[propext]` only)
- **Files:** [`src/verify_projected_workflow_parallel.py`](src/verify_projected_workflow_parallel.py), [`lean/ProjectedWorkflowParallelRegions.lean`](lean/ProjectedWorkflowParallelRegions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benedikt Bollig ([arXiv:2612.01334](https://arxiv.org/abs/2612.01334), *Deadlock-Free Parallel Regions for Projected Workflows*) formalizes global workflow programs (`def:global-programs`), inductive agent lifelines `LS(P)` (`def:lifelines`), payload matching (`def:payload-matching`), FIFO send-receive matching (`def:fifo`), and complete acyclic Message Sequence Charts (`def:msc`) for deadlock-free parallel regions.

## Our Verified Contribution

1. **Constructive (`4/4`, `[propext]` only, `0 Classical.choice`) Projected-Workflow Parallel Region Metatheory (Lean 4):** Over the global workflow AST, proves constructively: (a) lifeline-projection locality (`A notin LS(P) -> proj A P = []`); (b) exact disjoint-lifeline parallel commutativity (`LS(P1) cap LS(P2) = empty -> forall A, proj A (P1;P2) = proj A (P2;P1)`); (c) exact global FIFO channel balance (`countSnd src dst ch (proj src P) = countRcv src dst ch (proj dst P)` for EVERY program `P` and channel `(src, dst, ch)`); AND (d) `def:payload-matching` reflexivity & concatenation!
2. **MSC Acyclicity, Deadlock Rejection & 625-Case Payload-Matching Audit (Python `0/0/0`):** Audits `54` disjoint-lifeline commutativity checks, `9` complete acyclic MSCs + explicit cyclic deadlock rejection, and `625` exhaustive payload-matching checks.
