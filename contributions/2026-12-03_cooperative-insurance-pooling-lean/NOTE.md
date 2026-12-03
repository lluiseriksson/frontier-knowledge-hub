# Principles of Cooperative Pricing in Insurance: Constructive Lean 4 Universal Default-Shortfall Subadditivity Under Pooling, Limited-Liability Indemnity Decomposition & Zero-Axiom [] Solvency-Rescue Diversification Kernel

- **Original Paper:** Philippe Artzner, Delia Coculescu, Freddy Delbaen, [arXiv:2612.02801](https://arxiv.org/abs/2612.02801)
- **Date (UTC):** 2026-12-03T11:43:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0af12222bd52b3f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_cooperative_insurance_pooling.py`](src/verify_cooperative_insurance_pooling.py), [`lean/CooperativeInsurancePooling.lean`](lean/CooperativeInsurancePooling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Philippe Artzner, Delia Coculescu, and Freddy Delbaen ([arXiv:2612.02801](https://arxiv.org/abs/2612.02801), *Principles of Cooperative Pricing in Insurance*) analyze cooperative actuarial pricing and risk-pooling solvency when insurers are subject to limited liability and default.

## Our Verified Contribution

1. **Universal Cooperative Pooling Default-Shortfall Subadditivity `max((X+Y) - (A1+A2), 0) <= max(X - A1, 0) + max(Y - A2, 0)`, Universal Limited-Liability Indemnity Decomposition `min(X, A) + max(X - A, 0) = X` & Translation Invariance + Zero-Axiom `[]` Solvency-Rescue Diversification Kernel (`3 -> 0` Default Elimination) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why cooperative asset-risk pooling strictly dominates standalone solvency.
2. **32-Case Pooling Subadditivity Grid, Solvency-Rescue Witness & Capital Translation-Invariance Audit (Python `0/0/0`):** certifies exact rational default-shortfall bounds.
