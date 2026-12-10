# Sweep #28886 — A counterexample to a problem on de Groot dual iterations (`arXiv:2612.08431`, Cycle #3315)

- **Date:** 2026-12-10
- **Paper:** *A counterexample to a problem on de Groot dual iterations*, `arXiv:2612.08431` (`General Topology (math.GN)`)
- **Contribution:** [#25900 — `contributions/2026-12-10_de_groot_dual_counterexample/NOTE.md`](../contributions/2026-12-10_de_groot_dual_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28791` | **Verifier SHA-256:** `06548633f69ab3cc5fe00ec44dee673d362148f778a197433da32ec9bdb9ab84`
- **Verification:** **CLEAN PASS** — `python -W error verify_de_groot_dual_counterexample.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DeGrootDualCounterexample.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-topology suites confirming de Groot dual preorder reversal, double-dual meet preorder coincidence, and tau^{ddd} subset inclusion
- Formalized 20 Init-only Lean 4.36.0 theorems including preorder_reverse_involutive, topology_inclusion_trans, and strict_inclusion_gap (ALL_ZERO_BAD)
