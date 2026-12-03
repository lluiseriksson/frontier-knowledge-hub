# Observable Dynamic Mode Decomposition (ODMD): Constructive Lean 4 Zero-Axiom [] Universal Koopman Invariant-Subspace Multi-Step Closure Induction, Universal Approximate-Invariance Error Bound & Zero-Axiom [] Koopman Kernel

- **Original Paper:** Zhicheng Zhang, Hao Wu, Frank Noe, [arXiv:2612.03680](https://arxiv.org/abs/2612.03680)
- **Date (UTC):** 2026-12-03T14:18:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bba04a518a2259d9`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_odmd_koopman_invariant.py`](src/verify_odmd_koopman_invariant.py), [`lean/OdmdKoopmanInvariant.lean`](lean/OdmdKoopmanInvariant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhicheng Zhang, Hao Wu, and Frank Noe ([arXiv:2612.03680](https://arxiv.org/abs/2612.03680), *Observable Dynamic Mode Decomposition for Goal-oriented Model Reduction*) develop observable-augmented Koopman invariant subspaces and approximate-invariance prediction error bounds.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Koopman Invariant-Subspace Multi-Step Closure Induction (`V` closed under `K -> V (K^[n] x)` for ALL `n : Nat` on ANY State Space), Universal Approximate-Invariance Readout Error Bound (`|c1*e1 + c2*e2| <= (c1+c2)*eps`) & Zero-Axiom `[]` Koopman Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact multi-step dynamical closure and approximate readout stability.
2. **5-Step 2D Koopman Subspace Evolution (`243/128`) & Linear Readout Error Bound (`<= 2/5`) Audit (Python `0/0/0`):** certifies exact rational ODMD dynamics.
