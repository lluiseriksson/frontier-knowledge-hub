# A counterexample to a problem on de Groot dual iterations (`arXiv:2612.08431`)

- **Cycle:** `#3315` | **Contrib:** `#25900` | **Sweep:** `#28886`
- **Opportunity ID:** `OPP-2026-12-10-28791`
- **Domain:** `General Topology (math.GN)`
- **Python Verifier (`-W error`):** [`verify_de_groot_dual_counterexample.py`](./verify_de_groot_dual_counterexample.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=06548633f69ab3cc5fe00ec44dee673d362148f778a197433da32ec9bdb9ab84`
- **Lean 4.36.0 Module:** [`DeGrootDualCounterexample.lean`](./DeGrootDualCounterexample.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact finite-space de Groot dual operator tau^d specialization preorder reversal <=_{tau^d} == (>=_tau) (lem:opposite), meet preservation tau^{ddd} <= (tau cap tau^{dd})^d (lem:incl), and non-T0 4-point dual closure.

- Verified 3 exact finite-topology suites confirming de Groot dual preorder reversal, double-dual meet preorder coincidence, and tau^{ddd} subset inclusion
- Formalized 20 Init-only Lean 4.36.0 theorems including preorder_reverse_involutive, topology_inclusion_trans, and strict_inclusion_gap (ALL_ZERO_BAD)
