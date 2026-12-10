# A Constant-Competitive Algorithm for Online Metric Matching on the Line with o(log n) Amortized Recourse (`arXiv:2612.15455`)

- **Cycle:** `#3390` | **Contrib:** `#26760` | **Sweep:** `#29851`
- **Opportunity ID:** `OPP-2026-12-10-29756`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_omm_line_recourse_matching.py`](./verify_omm_line_recourse_matching.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=365302702bd384e1ad19b0627c40730ade9da807b06dbf47c7c1daf84d470519`
- **Lean 4.36.0 Module:** [`OmmLineRecourseMatching.lean`](./OmmLineRecourseMatching.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies disjoint optimal matching superadditivity OPT(R1)+OPT(R2) <= OPT(R1 union R2) (eq:opt-disjoint), (3+eps)-competitive line matching sequence bounds (eq:competitive-ratio), and augmenting-path symmetric-difference cardinality update (eq:rm-aux-update).

- Verified 3 exact-Q online matching suites confirming disjoint OPT superadditivity, (3+1/2)-competitive sequence execution, and augmenting symmetric-difference sizing
- Formalized 20 Init-only Lean 4.36.0 theorems including metric_line_triangle, augmenting_path_cardinality, and recourse_step_monotone (ALL_ZERO_BAD)
