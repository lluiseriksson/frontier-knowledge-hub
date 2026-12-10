# Uncertainty Is Not Always the Value of Computation: A Two-Stage Evidence Allocation Benchmark (`arXiv:2612.09562`)

- **Cycle:** `#2902` | **Contrib:** `#23667` | **Sweep:** `#26248`
- **Opportunity ID:** `OPP-2026-12-10-26153`
- **Domain:** `Machine Learning & Decision Theory (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_evidence_voc.py`](./verify_evidence_voc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=233f2fb0de089680cda25713152c4696d8b526a49304eb4d1ea29136b70cab5f`
- **Lean 4.36.0 Module:** [`EvidenceAllocationVOC.lean`](./EvidenceAllocationVOC.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Bayes risk gap R(m_tilde) - R(m^*) = (1/N) sum (m^*_i - m_tilde_i)*Delta_i >= 0, stage-2 VOC upper bounds 0 <= Delta <= min(p, 1 - p), and uncertainty-vs-VOC threshold reversals.

- Verified 3 exact-Q suites covering equal-budget VOC optimality, prior entropy-margin caps, and explicit reversal gain (3/20) over max-uncertainty allocation
- Formalized 20 Init-only Lean 4.36.0 theorems including excess_risk_two_items_swap, risk_swap_identity, and budget_conservation_two (ALL_ZERO_BAD)
