# Procurement Integrity at the Commitment Boundary (ISDOW): Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Commitment Policy Gate Soundness, Vendor-Neutral Pass-Through & Paid-Approval Implication

- **Original Paper:** Jinqian Zhang, Haojun Xia, Shujiang Wu, Chen Li, Jingkun Yue et al., [arXiv:2612.02980](https://arxiv.org/abs/2612.02980)
- **Date (UTC):** 2026-12-03T15:43:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c27470df60f17c0b`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_isdow_procurement_gate.py`](src/verify_isdow_procurement_gate.py), [`lean/IsdowProcurementGate.lean`](lean/IsdowProcurementGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinqian Zhang, Haojun Xia, Shujiang Wu, Chen Li, Jingkun Yue et al. ([arXiv:2612.02980](https://arxiv.org/abs/2612.02980), *From Vendor-Neutral Request to Paid Backend: Procurement Integrity at the Commitment Boundary of AI Coding Agents*) formalize Implicit Systemic Denial-of-Wallet (ISDOW) and show the deterministic Commitment Policy Gate intercepts 10/10 unapproved paid backends.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Commitment Policy Gate Soundness (`Paid b ∧ ¬ OrgApproved b -> ¬ gate b`), Vendor-Neutral Zero-Cost Pass-Through & Paid-Approval Implication (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves 0% unapproved paid finalizations with zero axioms.
2. **Exact-Q Truth-Table Commitment Gate Audit (Python `0/0/0`):** certifies `0` unapproved leaks and `0` neutral false blocks.
