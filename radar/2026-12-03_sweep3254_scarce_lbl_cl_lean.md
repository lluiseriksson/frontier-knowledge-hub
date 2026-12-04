# Sweep #3254 — Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets: Constructive Lean 4 Universal equal-compute tradeoff conservation proving shifting `d <= cPre` compute from label-free pretraining into supervised fine-tuning preserves exact total compute (`(cPre - d) + (cFt + d) = cPre + cFt`) (`arXiv:2612.02929`)

- **Date (UTC):** 2026-12-04T04:51:31Z
- **Original author(s):** Mahmoud Alyosify, Mirna Imbabi, Natalie Nashed, Hazem M. Abbas ([arXiv:2612.02929](https://arxiv.org/abs/2612.02929))
- **Contribution:** `contributions/2026-12-03_scarce-lbl-cl-lean` (#3163)
- **Verification:** Python `0/0/0` (`2c6af9cfa59b6ada`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal equal-compute tradeoff conservation proving shifting `d <= cPre` compute from label-free pretraining into supervised fine-tuning preserves exact total compute (`(cPre - d) + (cFt + d) = cPre + cFt`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Scarce-Label Contrastive Pretraining Equal-Compute Allocation Conservation) (`0/0/0`):** exact arithmetic audit (`2c6af9cfa59b6ada`).
