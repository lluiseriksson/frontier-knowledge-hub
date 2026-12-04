# AnoPrune: Training-Free Normality-Guided Token Pruning for Industrial Anomaly QA: Constructive Lean 4 Universal Normality-Pruning Quadratic Savings proving pruning `nNorm >= 1` normal-background tokens (`nKeep + nNorm = nTot`) strictly cuts self-attention cost `nKeep * nKeep < nTot * nTot`

- **Original Paper:** Soohwan So, Hongyeob Kim, Inpyo Song, Jangwon Lee, Sungeun Hong, [arXiv:2612.05432](https://arxiv.org/abs/2612.05432)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`291a7e5ba79bc3ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anoprune_ind_qa.py`](src/verify_anoprune_ind_qa.py), [`lean/AnopruneIndQa.lean`](lean/AnopruneIndQa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Soohwan So, Hongyeob Kim, Inpyo Song, Jangwon Lee, Sungeun Hong ([arXiv:2612.05432](https://arxiv.org/abs/2612.05432), *AnoPrune: Training-Free Normality-Guided Token Pruning for Industrial Anomaly QA*) study AnoPrune: Training-Free Normality-Guided Token Pruning for Industrial Anomaly QA.

## Our Verified Contribution

1. **Universal Normality-Pruning Quadratic Savings proving pruning `nNorm >= 1` normal-background tokens (`nKeep + nNorm = nTot`) strictly cuts self-attention cost `nKeep * nKeep < nTot * nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AnoPrune Normality-Guided Industrial-Anomaly Token Pruning Attention Savings) (Python `0/0/0`, `291a7e5ba79bc3ef`):** exact-Q/integer verification.
