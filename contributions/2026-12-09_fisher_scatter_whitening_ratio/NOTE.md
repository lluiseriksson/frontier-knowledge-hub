# DTA: Decoupled Two-Stage Vision-Language Alignment Method for Long-Tailed Dermoscopic Skin Lesion Classification (`arXiv:2612.10675`)

- **Cycle:** `#2488` | **Contrib:** `#20993` | **Sweep:** `#23164`
- **Opportunity ID:** `OPP-2026-12-09-22690`
- **Domain:** `Fisher Within/Between Scatter Decomposition & Vision-Language Alignment (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_fisher_scatter_whitening_ratio.py`](./verify_fisher_scatter_whitening_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=95b80b01ad7e1c1363e4650b7b2b9d9d2503af2068d7b3245ee6b017cc65e476`
- **Lean 4.36.0 Module:** [`lean/FisherScatterWhiteningRatio.lean`](./lean/FisherScatterWhiteningRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Fisher ANOVA within+between scatter conservation, normalized softmax simplex bounds, and Cauchy-Schwarz embedding alignment.

- Verified 3 exact-Q Fisher within+between variance identity, softmax simplex, and alignment Cauchy-Schwarz checks
- Formalized 20 Init-only Lean 4.36.0 theorems including two_point_anova_split, fisher_within_le_total, and intra_class_tighten (ALL_ZERO_BAD)
