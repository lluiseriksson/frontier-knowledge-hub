# AdjointMimic: Hybrid Physics-Neural Adjoints for Generalizable Musculoskeletal Motion Imitation: Constructive Lean 4 Universal Hybrid Adjoint Error Dominance proving hybrid error `eHyb` bounded by both physics and neural adjoint errors satisfies `2 * eHyb <= ePhys + eNeur`

- **Original Paper:** Pingchuan Ma, Yifan Li, Zhi Tu, Mayank Darbari, Zhen Tan, Liang Wu, [arXiv:2612.00517](https://arxiv.org/abs/2612.00517)
- **Date (UTC):** 2026-12-04T12:06:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d64c7986fd3ab94`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adjointmimic_hybrid_grad.py`](src/verify_adjointmimic_hybrid_grad.py), [`lean/AdjointmimicHybridGrad.lean`](lean/AdjointmimicHybridGrad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pingchuan Ma, Yifan Li, Zhi Tu, Mayank Darbari, Zhen Tan, Liang Wu ([arXiv:2612.00517](https://arxiv.org/abs/2612.00517), *AdjointMimic: Hybrid Physics-Neural Adjoints for Generalizable Musculoskeletal Motion Imitation*) study AdjointMimic: Hybrid Physics-Neural Adjoints for Generalizable Musculoskeletal Motion Imitation.

## Our Verified Contribution

1. **Universal Hybrid Adjoint Error Dominance proving hybrid error `eHyb` bounded by both physics and neural adjoint errors satisfies `2 * eHyb <= ePhys + eNeur` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdjointMimic Hybrid Physics-Neural Adjoint Error Dominance) (Python `0/0/0`, `5d64c7986fd3ab94`):** exact-Q/integer verification.
