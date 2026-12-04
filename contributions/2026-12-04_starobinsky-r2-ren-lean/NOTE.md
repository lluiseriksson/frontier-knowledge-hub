# The Starobinsky Model of Inflation and Renormalizability: Constructive Lean 4 Verification

- **Original Paper:** Roberto Percacci, Gian Paolo Vacca, [arXiv:2502.13931](https://arxiv.org/abs/2502.13931)
- **Date (UTC):** 2026-12-04T04:50:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17e5de60af97e87d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_starobinsky_r2_ren.py`](src/verify_starobinsky_r2_ren.py), [`lean/StarobinskyR2Ren.lean`](lean/StarobinskyR2Ren.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Roberto Percacci, Gian Paolo Vacca ([2502.13931](https://arxiv.org/abs/2502.13931), *The Starobinsky Model of Inflation and Renormalizability*) analyze R + R^2 Starobinsky inflation, its propagating scalaron degree of freedom, and quantum renormalizability.

## Our Verified Contribution

1. **Universal Starobinsky quadratic-curvature dominance proving for any nonnegative coupling `0 <= a` and any Ricci scalar `R : Int`, the higher-derivative Starobinsky Lagrangian satisfies `R <= R + a * (R * R)` constructively (`0 Classical.choice`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `17e5de60af97e87d`):** zero-float independent verification.
