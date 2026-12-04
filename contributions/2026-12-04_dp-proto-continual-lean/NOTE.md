# Interpretable Differentially Private Continual Learning with Prototype-Based Classifiers: Constructive Lean 4 Universal sequential DP composition proving adding a new continual-learning task with privacy budget `eps` increments total basic-composition spend by exact `eps` (`(T + 1) * eps = T * eps + eps`)

- **Original Paper:** Yuan He, Talal Alrawajfeh, Wachirapatra Mahatubgris, Agil Aghasanli, Mikko A. Heikkilä, Plamen Angelov, [arXiv:2612.01358](https://arxiv.org/abs/2612.01358)
- **Date (UTC):** 2026-12-04T09:45:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`caf084792bb87db7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dp_proto_continual.py`](src/verify_dp_proto_continual.py), [`lean/DpProtoContinual.lean`](lean/DpProtoContinual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan He, Talal Alrawajfeh, Wachirapatra Mahatubgris, Agil Aghasanli, Mikko A. Heikkilä, Plamen Angelov ([arXiv:2612.01358](https://arxiv.org/abs/2612.01358), *Interpretable Differentially Private Continual Learning with Prototype-Based Classifiers*) study Interpretable Differentially Private Continual Learning with Prototype-Based Classifiers.

## Our Verified Contribution

1. **Universal sequential DP composition proving adding a new continual-learning task with privacy budget `eps` increments total basic-composition spend by exact `eps` (`(T + 1) * eps = T * eps + eps`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Differentially Private Continual-Prototype Sequential Composition Identity) (Python `0/0/0`, `caf084792bb87db7`):** exact-Q/integer verification.
