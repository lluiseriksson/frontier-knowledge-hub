# A Primitive Trace Formula: Constructive Lean 4 Universal SL_2(Z) Imprimitive-Square Trace Identity Tr(M^2) = Tr(M)^2 - 2, Universal Hyperbolic Discriminant Separation (t^2-2)^2 - 4 = t^2(t^2-4) & Zero-Axiom [] Arnold-Cat Lucas Kernel

- **Original Paper:** Tian An Wong, [arXiv:2612.01817](https://arxiv.org/abs/2612.01817)
- **Date (UTC):** 2026-12-03T11:43:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7994c872af1f4830`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_primitive_trace_sl2_hyperbolic.py`](src/verify_primitive_trace_sl2_hyperbolic.py), [`lean/PrimitiveTraceSL2Hyperbolic.lean`](lean/PrimitiveTraceSL2Hyperbolic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tian An Wong ([arXiv:2612.01817](https://arxiv.org/abs/2612.01817), *A primitive trace formula: General expansions*) develops a general framework for primitisation of the stable trace formula isolating primitive conjugacy-class contributions.

## Our Verified Contribution

1. **Universal `SL_2(Z)` Square-Trace Identity `Tr(M^2) = (Tr M)^2 - 2`, Universal Hyperbolic Imprimitive-Orbit Discriminant Factorization `(t^2 - 2)^2 - 4 = t^2 * (t^2 - 4) > t^2 - 4` (for ALL `t >= 3`) & Zero-Axiom `[]` Primitive Arnold-Cat Lucas Orbit `(2, 3, 7, 18, 47)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively strict discriminant separation of primitive hyperbolic classes from imprimitive powers.
2. **Arnold-Cat `SL_2(Z)` Power-Trace Sequence, 4-Matrix Imprimitive Discriminant Separation & `n = 6` Möbius Sieve Audit (Python `0/0/0`):** certifies exact hyperbolic orbital algebra.
