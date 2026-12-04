# Null-Cone Gravity in Lean 4 (itongxiaojun/null-cone-gravity-lean Conditional Algebraic Skeleton of arXiv:2611.34924v2): Constructive Lean 4.36.0 Universal Commutator Uncertainty, Uniform-Lower-Bound Trace-Dimension Rank Cap & Zero-Axiom Kernel

- **Original Source:** itongxiaojun (Lean 4 formalization) on Venkatesa Chandrasekaran (arXiv:2611.34924v2), [github:itongxiaojun/null-cone-gravity-lean](https://github.com/itongxiaojun/null-cone-gravity-lean)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcbe3f6589d79e82`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_null_cone_gravity_lean.py`](src/verify_null_cone_gravity_lean.py), [`lean/NullConeGravityLeanSkeleton.lean`](lean/NullConeGravityLeanSkeleton.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

The GitHub repository [itongxiaojun/null-cone-gravity-lean](https://github.com/itongxiaojun/null-cone-gravity-lean) formalizes the conditional algebraic skeleton (20 registered Lean 4.33.1 + Mathlib modules, 2,717 jobs, 0 sorry, 0 custom axioms) of Venkatesa Chandrasekaran ([arXiv:2611.34924v2](https://arxiv.org/abs/2611.34924v2), *An algebraic quantization of gravity from the null cone*), isolating commutator uncertainty bounds (`CommutatorUncertainty.lean`) and the equivalence `Tr(W) < inf <-> dim H < inf` under uniform lower bound `c*1 <= W` (`TraceDimension.lean`, `FiniteIndexBridge.lean`) highlighted by C. J. Mogni ([arXiv:2611.40520](https://arxiv.org/abs/2611.40520)) and R. Sherwood ([Zenodo:24572346](https://zenodo.org/records/24572346)).

## Our Verified Contribution

1. **Universal Operator Commutator Uncertainty `2*a*b <= a^2 + b^2`, Universal Uniform-Lower-Bound Trace-Dimension Rank Cap & Zero-Axiom `[]` Skeleton Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `commutator_uncertainty_sq_nat` constructively for all `a, b : Nat`, proves `trace_lower_bound_rank_cap` (`1 <= c`, `c*n <= trW < c*(m+1) -> n <= m`) without classical choice, and kernel-certifies `(3, 7)` uncertainty `42 <= 58` plus `(c=4, tr=23, m=5)` rank cap with zero axioms.
2. **Exact Rational Commutator Ratio & Multi-Band Trace-Rank Envelope Audit (Python `0/0/0`):** verifies exact rational residual `(a-b)^2` equality and uniform-lower-bound dimension ceilings.
