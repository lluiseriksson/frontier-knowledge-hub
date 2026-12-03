# Sweep #582 — Spatiotemporally Robust STL Motion Planning via MILP: Constructive Lean 4 Quantitative STL De Morgan Duality, 1-Lipschitz Disturbance Bound & Big-M MILP Soundness (`arXiv:2612.02197`)

- **Date (UTC):** 2026-12-03T02:44:33Z
- **Original author(s):** Aron Karakai & Lars Lindemann ([arXiv:2612.02197](https://arxiv.org/abs/2612.02197))
- **Contribution:** `contributions/2026-12-03_stl-spatiotemporal-robustness-lipschitz-and-bigm-milp-lean` (#566)
- **Verification:** Python `0/0/0` (`54644dacacf39861`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Quantitative STL 1-Lipschitz Margin & Big-M MILP Soundness (Lean 4 `3/3`, `0 Classical.choice`):** proves De Morgan duality, universal 1-Lipschitz robustness bound for all STL formulas, and Big-M indicator soundness.
  - **157-Check STL/MILP Audit (`0/0/0`):** verifies De Morgan, nested `G/F` spatial-perturbation Lipschitz bounds, and 121 Big-M constraints.
