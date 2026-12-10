# Sweep #26248 — Uncertainty Is Not Always the Value of Computation: A Two-Stage Evidence Allocation Benchmark (`arXiv:2612.09562`, Cycle #2902)

- **Date:** 2026-12-10
- **Paper:** *Uncertainty Is Not Always the Value of Computation: A Two-Stage Evidence Allocation Benchmark*, `arXiv:2612.09562` (`Machine Learning & Decision Theory (cs.LG)`)
- **Contribution:** [#23667 — `contributions/2026-12-10_evidence_allocation_voc/NOTE.md`](../contributions/2026-12-10_evidence_allocation_voc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26153` | **Verifier SHA-256:** `233f2fb0de089680cda25713152c4696d8b526a49304eb4d1ea29136b70cab5f`
- **Verification:** **CLEAN PASS** — `python -W error verify_evidence_voc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EvidenceAllocationVOC.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering equal-budget VOC optimality, prior entropy-margin caps, and explicit reversal gain (3/20) over max-uncertainty allocation
- Formalized 20 Init-only Lean 4.36.0 theorems including excess_risk_two_items_swap, risk_swap_identity, and budget_conservation_two (ALL_ZERO_BAD)
