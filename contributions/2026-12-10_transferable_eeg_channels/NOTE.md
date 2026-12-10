# Learning Transferable Channels for Exact-Budget Domain Generalization in Cross-Subject EEG Emotion Recognition (`arXiv:2612.09349`)

- **Cycle:** `#2988` | **Contrib:** `#24133` | **Sweep:** `#26779`
- **Opportunity ID:** `OPP-2026-12-10-26684`
- **Domain:** `Human-Computer Interaction & Machine Learning (cs.HC; cs.AI; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_transferable_eeg.py`](./verify_transferable_eeg.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8ab214fd00e6ab1db15c24165f14eda3de8d7bf6699d88f1207c77537ed0e75a`
- **Lean 4.36.0 Module:** [`TransferableEEGChannels.lean`](./TransferableEEGChannels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Frank-Wolfe simplex update conservation alpha' = alpha + eta*(e_q - alpha), duality gap nonnegativity delta_r >= 0, Straight-Through Estimator forward identity m_tilde = h, and K-budget mask + Jaccard bounds eq:selection-jaccard.

- Verified 3 exact-Q/combinatorial suites covering Frank-Wolfe simplex feasibility/duality gap, TopK straight-through identity, and Jaccard bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including fw_simplex_sum_preserved, fw_gap_nonneg, and ste_forward_identity (ALL_ZERO_BAD)
