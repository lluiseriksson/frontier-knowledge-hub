# Conformality Is Not Preserved by the Smyth Powerspace Construction (`arXiv:2612.08674`)

- **Cycle:** `#3242` | **Contrib:** `#25497` | **Sweep:** `#28368`
- **Opportunity ID:** `OPP-2026-12-10-28273`
- **Domain:** `General Topology (math.GN)`
- **Python Verifier (`-W error`):** [`verify_smyth_powerspace_nonconformal.py`](./verify_smyth_powerspace_nonconformal.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=12661ebaf3a4a548a81b932d4e720f1acefa0a26508c0089a4bbcd475e4f47a1`
- **Lean 4.36.0 Module:** [`SmythPowerspaceNonconformal.lean`](./SmythPowerspaceNonconformal.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite dcpo upward-closed saturated union closure (lem:union), Smyth superset ordering and empty incidence filter W = {A : I(A) == empty} (eq:W), and strict open-set containment separation O(Q^2(Sigma P)) subsetneq sigma(K(Q(Sigma P))) (thm:main).

- Verified 3 exact order-topological combinatorial suites confirming saturated union closure on {0 < 1, 0 < 2}, empty incidence filter intersection, and strict containment gap
- Formalized 20 Init-only Lean 4.36.0 theorems including smyth_order_reverse_inclusion, scott_open_strict_containment, and dcpo_directed_upper_bound (ALL_ZERO_BAD)
