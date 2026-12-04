# Semantic IDs Are Interfaces: Stability-Constrained Evolution for Continual Generative Recommendation: Constructive Lean 4 Universal SID-churn retention monotonicity proving tighter churn caps (`k1 <= k2 <= n`) guarantee strictly higher or equal stable interface retention (`n - k2 <= n - k1`) and exact conservation `(n - k) + k = n`

- **Original Paper:** Jinfeng Xu, Zheyu Chen, Ziyue Peng, Shuo Yang, Jinze Li, Jian Chen, [arXiv:2612.01572](https://arxiv.org/abs/2612.01572)
- **Date (UTC):** 2026-12-04T02:34:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a2c36d2b9dfa4eea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sid_continual_stab.py`](src/verify_sid_continual_stab.py), [`lean/SidContinualStab.lean`](lean/SidContinualStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinfeng Xu, Zheyu Chen, Ziyue Peng, Shuo Yang, Jinze Li, Jian Chen ([arXiv:2612.01572](https://arxiv.org/abs/2612.01572), *Semantic IDs Are Interfaces: Stability-Constrained Evolution for Continual Generative Recommendation*) study Semantic IDs Are Interfaces: Stability-Constrained Evolution for Continual Generative Recommendation.

## Our Verified Contribution

1. **Universal SID-churn retention monotonicity proving tighter churn caps (`k1 <= k2 <= n`) guarantee strictly higher or equal stable interface retention (`n - k2 <= n - k1`) and exact conservation `(n - k) + k = n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Continual Semantic-ID Interface Stability Retention Bound) (Python `0/0/0`, `a2c36d2b9dfa4eea`):** exact-Q/integer verification.
