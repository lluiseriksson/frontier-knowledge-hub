# Same Goal, Wrong Plan-Goal-Image Attacks on World-Model Planning: Constructive Lean 4 Universal plan-hijack inflation proving whenever an adversarially perturbed goal image induces a strictly higher-cost trajectory (`cCl < cAtk`), excess execution cost `cAtk - cCl` is strictly positive (`1 <= cAtk - cCl` and `cCl + (cAtk - cCl) = cAtk`)

- **Original Paper:** Hyungmin Kim, Jinhyeok Jang, Min-Gyu Kim, [arXiv:2612.00695](https://arxiv.org/abs/2612.00695)
- **Date (UTC):** 2026-12-04T12:05:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86d8fbffc867fa61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_goalimg_wm_attack.py`](src/verify_goalimg_wm_attack.py), [`lean/GoalimgWmAttack.lean`](lean/GoalimgWmAttack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyungmin Kim, Jinhyeok Jang, Min-Gyu Kim ([arXiv:2612.00695](https://arxiv.org/abs/2612.00695), *Same Goal, Wrong Plan-Goal-Image Attacks on World-Model Planning*) study Same Goal, Wrong Plan-Goal-Image Attacks on World-Model Planning.

## Our Verified Contribution

1. **Universal plan-hijack inflation proving whenever an adversarially perturbed goal image induces a strictly higher-cost trajectory (`cCl < cAtk`), excess execution cost `cAtk - cCl` is strictly positive (`1 <= cAtk - cCl` and `cCl + (cAtk - cCl) = cAtk`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (World-Model Goal-Image Attack Plan-Cost Inflation Bound) (Python `0/0/0`, `86d8fbffc867fa61`):** exact-Q/integer verification.
