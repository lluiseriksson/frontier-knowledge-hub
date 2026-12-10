# Sweep #28368 — Conformality Is Not Preserved by the Smyth Powerspace Construction (`arXiv:2612.08674`, Cycle #3242)

- **Date:** 2026-12-10
- **Paper:** *Conformality Is Not Preserved by the Smyth Powerspace Construction*, `arXiv:2612.08674` (`General Topology (math.GN)`)
- **Contribution:** [#25497 — `contributions/2026-12-10_smyth_powerspace_nonconformal/NOTE.md`](../contributions/2026-12-10_smyth_powerspace_nonconformal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28273` | **Verifier SHA-256:** `12661ebaf3a4a548a81b932d4e720f1acefa0a26508c0089a4bbcd475e4f47a1`
- **Verification:** **CLEAN PASS** — `python -W error verify_smyth_powerspace_nonconformal.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SmythPowerspaceNonconformal.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact order-topological combinatorial suites confirming saturated union closure on {0 < 1, 0 < 2}, empty incidence filter intersection, and strict containment gap
- Formalized 20 Init-only Lean 4.36.0 theorems including smyth_order_reverse_inclusion, scott_open_strict_containment, and dcpo_directed_upper_bound (ALL_ZERO_BAD)
