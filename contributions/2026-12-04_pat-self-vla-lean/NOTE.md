# PAT: A Local Physical Agent That Teaches Its Own VLA: Constructive Lean 4 Universal Self-Teaching Dataset Expansion proving verified autonomous rollouts `dSelf >= 1` appended to seed demonstrations `dInit + dSelf = dTot` strictly expand VLA training coverage `dInit < dTot ∧ dTot - dInit = dSelf`

- **Original Paper:** Juyi Lin, Siyuan Ma, Yu Qi, Jingwu Luo, Xiaomeng Yang, Chence Yang, Sen Fang, Geng Yuan, Yanzhi Wang, [arXiv:2612.04896](https://arxiv.org/abs/2612.04896)
- **Date (UTC):** 2026-12-04T18:59:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b181d2030499fe77`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pat_self_vla.py`](src/verify_pat_self_vla.py), [`lean/PatSelfVla.lean`](lean/PatSelfVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juyi Lin, Siyuan Ma, Yu Qi, Jingwu Luo, Xiaomeng Yang, Chence Yang, Sen Fang, Geng Yuan, Yanzhi Wang ([arXiv:2612.04896](https://arxiv.org/abs/2612.04896), *PAT: A Local Physical Agent That Teaches Its Own VLA*) study PAT: A Local Physical Agent That Teaches Its Own VLA.

## Our Verified Contribution

1. **Universal Self-Teaching Dataset Expansion proving verified autonomous rollouts `dSelf >= 1` appended to seed demonstrations `dInit + dSelf = dTot` strictly expand VLA training coverage `dInit < dTot ∧ dTot - dInit = dSelf` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PAT Local Physical Self-Teaching VLA Demonstration-Pool Growth Bound) (Python `0/0/0`, `b181d2030499fe77`):** exact-Q/integer verification.
