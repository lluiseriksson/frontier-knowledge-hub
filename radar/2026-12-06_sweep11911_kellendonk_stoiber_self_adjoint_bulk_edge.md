# Sweep #11911 — Self-Adjoint Extensions, von Neumann Unitaries, and Relative Bulk-Edge Correspondence (`arXiv:2510.01368`, Cycle #1024)

- **Date:** 2026-12-06
- **Paper:** *The role of self-adjoint extensions in the bulk-edge correspondence*, `arXiv:2510.01368` (`Operator Algebras, Topological Insulators & K-Theory`)
- **Contribution:** [#11180 — `contributions/2026-12-06_kellendonk_stoiber_self_adjoint_bulk_edge/NOTE.md`](../contributions/2026-12-06_kellendonk_stoiber_self_adjoint_bulk_edge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11941` | **Lemma ID:** `LEM-2026-12-06-333316383`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kellendonk_stoiber_self_adjoint_bulk_edge.py`, `-W error`, 95 checks: exact Toeplitz bulk-edge projection ranks & von Neumann unitary extension spectral shifts) + Lean 4.36.0 (`KellendonkStoiberSelfAdjointBulkEdge.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `156bd7eef50c999a1f7e6f3f6b825462712a2d2e3211db10ed80609d3e44fd04`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Strong Affiliation Criterion for Bulk-Edge Correspondence: proves [H_hat]_1 = partial([H]_0) holds whenever F(H_hat) lies in the conditional unitization or (H_hat+i)^{-1} in M_N(A_hat) with semiboundedness.
- Relative Correspondence & von Neumann Edge Modes: captures anomalous bulk-edge violations via relative bulk-difference-interface pairs and von Neumann boundary unitaries.
