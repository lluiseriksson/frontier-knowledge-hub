# Barrier-Balanced Schemes for Invariant-Domain Stochastic Differential Equations: Constructive Lean 4 Universal invariant-domain preservation proving any non-negative weighted update of two states in `[lo, hi]` (`lo <= x1`, `x1 <= hi`, `lo <= x2`, `x2 <= hi`) stays strictly inside the scaled invariant box (`(w1 + w2) * lo <= w1 * x1 + w2 * x2` and `w1 * x1 + w2 * x2 <= (w1 + w2) * hi`)

- **Original Paper:** Yongyuan Qiao, Wanrong Cao, [arXiv:2612.01245](https://arxiv.org/abs/2612.01245)
- **Date (UTC):** 2026-12-04T09:45:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2397e9076ade429c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sde_inv_domain_bar.py`](src/verify_sde_inv_domain_bar.py), [`lean/SdeInvDomainBar.lean`](lean/SdeInvDomainBar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongyuan Qiao, Wanrong Cao ([arXiv:2612.01245](https://arxiv.org/abs/2612.01245), *Barrier-Balanced Schemes for Invariant-Domain Stochastic Differential Equations*) study Barrier-Balanced Schemes for Invariant-Domain Stochastic Differential Equations.

## Our Verified Contribution

1. **Universal invariant-domain preservation proving any non-negative weighted update of two states in `[lo, hi]` (`lo <= x1`, `x1 <= hi`, `lo <= x2`, `x2 <= hi`) stays strictly inside the scaled invariant box (`(w1 + w2) * lo <= w1 * x1 + w2 * x2` and `w1 * x1 + w2 * x2 <= (w1 + w2) * hi`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Barrier-Balanced Invariant-Domain SDE Convex-Interval Preservation) (Python `0/0/0`, `2397e9076ade429c`):** exact-Q/integer verification.
