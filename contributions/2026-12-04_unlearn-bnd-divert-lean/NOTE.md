# Boundary-Diverting Unlearnable Examples against Linear Probing: Constructive Lean 4 Universal unlearnability suppression proving driving poisoned linear-probe accuracy strictly below clean accuracy (`aUn < aCl`) yields strictly positive protection gap (`1 <= aCl - aUn` and `aUn + (aCl - aUn) = aCl`)

- **Original Paper:** Zhihao Li, Jiale Cai, Gezheng Xu, Ruiyi Fang, Hao Zheng, Ruizhi Pu, [arXiv:2612.01002](https://arxiv.org/abs/2612.01002)
- **Date (UTC):** 2026-12-04T12:05:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3234782374fbfd3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unlearn_bnd_divert.py`](src/verify_unlearn_bnd_divert.py), [`lean/UnlearnBndDivert.lean`](lean/UnlearnBndDivert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihao Li, Jiale Cai, Gezheng Xu, Ruiyi Fang, Hao Zheng, Ruizhi Pu ([arXiv:2612.01002](https://arxiv.org/abs/2612.01002), *Boundary-Diverting Unlearnable Examples against Linear Probing*) study Boundary-Diverting Unlearnable Examples against Linear Probing.

## Our Verified Contribution

1. **Universal unlearnability suppression proving driving poisoned linear-probe accuracy strictly below clean accuracy (`aUn < aCl`) yields strictly positive protection gap (`1 <= aCl - aUn` and `aUn + (aCl - aUn) = aCl`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Boundary-Diverting Unlearnable-Example Linear-Probe Suppression Gap) (Python `0/0/0`, `a3234782374fbfd3`):** exact-Q/integer verification.
