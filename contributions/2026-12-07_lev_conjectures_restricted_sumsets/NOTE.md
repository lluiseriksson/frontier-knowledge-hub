# Cycle #1352 — On Three Conjectures of Lev on Restricted Sumsets

- **Source:** [arXiv:2612.06900](https://arxiv.org/abs/2612.06900) (`math.NT` / `math.CO`)
- **Author:** Yujie Wang
- **Scope:** Explicit construction and exhaustive verification of Theorem `thm:counter` in $(\mathbb{Z}_4)^d$ ($d=3, 4$, orders $64$ and $256$) disproving Lev's conjecture by $d - 2$, alongside `eq:lev`, `cor:lev` ($|G[2]|$ torsion bound), and restricted 2-fold Chowla (`cor:chowla`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_lev_conjectures_restricted_sumsets.py`](verify_lev_conjectures_restricted_sumsets.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`LevConjecturesRestrictedSumsets.lean`](lean/LevConjecturesRestrictedSumsets.lean)
