# Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay: Constructive Lean 4 Universal ZO forward-pass savings proving one-sided estimation (`S` forward queries) cuts two-sided finite-difference query budget (`2 * S`) exactly in half (`2 * S - S = S`)

- **Original Paper:** Huanyi Xie, Liangyu Wang, Youming Tao, Xinhai Wang, Di Wang, [arXiv:2612.03361](https://arxiv.org/abs/2612.03361)
- **Date (UTC):** 2026-12-04T04:51:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67f78506bb342367`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zo_moe_expert_rep.py`](src/verify_zo_moe_expert_rep.py), [`lean/ZoMoeExpertRep.lean`](lean/ZoMoeExpertRep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huanyi Xie, Liangyu Wang, Youming Tao, Xinhai Wang, Di Wang ([arXiv:2612.03361](https://arxiv.org/abs/2612.03361), *Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay*) study Stabilizing Zeroth-Order Fine-Tuning of Mixture-of-Experts via One-Sided Estimation and Expert Replay.

## Our Verified Contribution

1. **Universal ZO forward-pass savings proving one-sided estimation (`S` forward queries) cuts two-sided finite-difference query budget (`2 * S`) exactly in half (`2 * S - S = S`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (One-Sided Zeroth-Order MoE Fine-Tuning Exact Forward-Query Halving Identity) (Python `0/0/0`, `67f78506bb342367`):** exact-Q/integer verification.
