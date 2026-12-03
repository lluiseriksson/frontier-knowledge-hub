# RelLens Floating-Point Constraint Solving (Rounding-Aware Taylor Models): Constructive Lean 4 Universal Interval-Remainder Addition & Rounding-Inflation Soundness, Domain-Contraction Intersection Soundness & Zero-Axiom [] Kernel

- **Original Paper:** Junjie Li, Yufeng Zhang, Kenli Li, Zhenbang Chen, Ji Wang, [arXiv:2612.01505](https://arxiv.org/abs/2612.01505)
- **Date (UTC):** 2026-12-03T15:43:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf3ca6994cab66d4`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rellens_taylor_model.py`](src/verify_rellens_taylor_model.py), [`lean/RellensTaylorModel.lean`](lean/RellensTaylorModel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junjie Li, Yufeng Zhang, Kenli Li, Zhenbang Chen, and Ji Wang ([arXiv:2612.01505](https://arxiv.org/abs/2612.01505), *RelLens: Relational Reasoning for Floating-Point Constraint Solving*) combine rounding-aware Taylor models (polynomial part + interval remainder) with relational domain contraction to solve all 40,651 SMT-LIB benchmarks.

## Our Verified Contribution

1. **Universal Rounding-Aware Taylor-Model Addition & Rounding-Inflation Soundness (`lo1+lo2-eps <= r1+r2+err <= hi1+hi2+eps`), Universal Relational Domain-Contraction Intersection Soundness (`x ∈ [a,b] ∩ [c,d] -> x ∈ [max a c, min b d]`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves core soundness of RelLens enclosures.
2. **Exact-Q Taylor-Model Addition, Rounding Inflation & Contraction Audit (Python `0/0/0`):** certifies exact rational interval containment.
