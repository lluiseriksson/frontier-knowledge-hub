# Computationally Indistinguishable Learnig (`arXiv:2612.08432`)

- **Cycle:** `#3314` | **Contrib:** `#25899` | **Sweep:** `#28885`
- **Opportunity ID:** `OPP-2026-12-10-28790`
- **Domain:** `Machine Learning / AI / Complexity / Cryptography (cs.LG; cs.AI; cs.CC; cs.CR)`
- **Python Verifier (`-W error`):** [`verify_comp_indistinguishable_learn.py`](./verify_comp_indistinguishable_learn.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a8f95ac1a0afe938e908e5d46a6bd3ddaff716566a0dc4ae1ab59740253f3df5`
- **Lean 4.36.0 Module:** [`CompIndistinguishableLearn.lean`](./CompIndistinguishableLearn.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact dual characterization SD(P, Q) = (1/2) sum |P-Q| = max_{Dis} |Pr[Dis(P)=1] - Pr[Dis(Q)=1]| = 3/20 over all 2^5 boolean distinguishers (thm:equivalence_dist), SI-PAC to PAC accuracy conversion >= 19/20 (thm:SI_PAC_PAC), and hybrid SD triangle.

- Verified 3 exact-Q cryptographic learning suites confirming Scheffe-set statistical distance duality 3/20 over all 32 distinguishers and SI-PAC accuracy bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including sd_to_pac_accuracy, sd_triangle_inequality, and total_prob_complement (ALL_ZERO_BAD)
