# FedNAP: Nuisance-Aware Federated Preference Learning for LLM Alignment: Constructive Lean 4 Universal nuisance-invariance proving any client-specific additive nuisance `nu` cancels identically from pairwise Bradley-Terry preference margins (`(uW + nu) - (uL + nu) = uW - uL`)

- **Original Paper:** Jiachao Zhang, Lingfan Tan, Jinjin Gong, Guo-Sen Xie, Xiangbo Shu, Binqian Xu, [arXiv:2612.00961](https://arxiv.org/abs/2612.00961)
- **Date (UTC):** 2026-12-04T12:05:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3ff00088bde4aa39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fednap_nuis_cancel.py`](src/verify_fednap_nuis_cancel.py), [`lean/FednapNuisCancel.lean`](lean/FednapNuisCancel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiachao Zhang, Lingfan Tan, Jinjin Gong, Guo-Sen Xie, Xiangbo Shu, Binqian Xu ([arXiv:2612.00961](https://arxiv.org/abs/2612.00961), *FedNAP: Nuisance-Aware Federated Preference Learning for LLM Alignment*) study FedNAP: Nuisance-Aware Federated Preference Learning for LLM Alignment.

## Our Verified Contribution

1. **Universal nuisance-invariance proving any client-specific additive nuisance `nu` cancels identically from pairwise Bradley-Terry preference margins (`(uW + nu) - (uL + nu) = uW - uL`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FedNAP Federated Preference-Learning Nuisance Cancellation) (Python `0/0/0`, `3ff00088bde4aa39`):** exact-Q/integer verification.
