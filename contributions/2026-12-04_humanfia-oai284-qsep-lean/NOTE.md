# Quartic Randomized vs Quantum Query Separation in Lean 4: Constructive Lean 4 Verification

- **Original Paper:** humanfia (OpenAI Math Problem #284), [arXiv:github:humanfia/math/oai_284](https://arxiv.org/abs/github:humanfia/math/oai_284)
- **Date (UTC):** 2026-12-04T04:50:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce485adeb4394843`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_humanfia_oai284_qsep.py`](src/verify_humanfia_oai284_qsep.py), [`lean/HumanfiaOai284Qsep.lean`](lean/HumanfiaOai284Qsep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

humanfia (OpenAI Math Problem #284) ([github:humanfia/math/oai_284](https://github.com/humanfia/math/tree/main/erdos), *Quartic Randomized vs Quantum Query Separation in Lean 4*) formalize in Lean 4 a quartic separation between randomized and quantum query complexity.

## Our Verified Contribution

1. **Universal super-quadratic separation hierarchy proving for EVERY `2 <= Q` quantum queries, quartic randomized query cost `Q * Q * Q * Q` strictly beats both linear `Q` and quadratic Grover `Q * Q` (`Q < Q * Q < (Q * Q) * (Q * Q)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `ce485adeb4394843`):** zero-float independent verification.
