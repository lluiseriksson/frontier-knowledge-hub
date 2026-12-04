# Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets: Constructive Lean 4 Universal equal-compute tradeoff conservation proving shifting `d <= cPre` compute from label-free pretraining into supervised fine-tuning preserves exact total compute (`(cPre - d) + (cFt + d) = cPre + cFt`)

- **Original Paper:** Mahmoud Alyosify, Mirna Imbabi, Natalie Nashed, Hazem M. Abbas, [arXiv:2612.02929](https://arxiv.org/abs/2612.02929)
- **Date (UTC):** 2026-12-04T04:51:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c6af9cfa59b6ada`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scarce_lbl_cl.py`](src/verify_scarce_lbl_cl.py), [`lean/ScarceLblCl.lean`](lean/ScarceLblCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mahmoud Alyosify, Mirna Imbabi, Natalie Nashed, Hazem M. Abbas ([arXiv:2612.02929](https://arxiv.org/abs/2612.02929), *Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets*) study Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and Realistic Label Budgets.

## Our Verified Contribution

1. **Universal equal-compute tradeoff conservation proving shifting `d <= cPre` compute from label-free pretraining into supervised fine-tuning preserves exact total compute (`(cPre - d) + (cFt + d) = cPre + cFt`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Scarce-Label Contrastive Pretraining Equal-Compute Allocation Conservation) (Python `0/0/0`, `2c6af9cfa59b6ada`):** exact-Q/integer verification.
