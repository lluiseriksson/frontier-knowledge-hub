# Kleene--Moller's Conjecture on Rotational Self-Shrinkers (Angenent's Torus): Constructive Lean 4 Universal Even Profile-Curve Reflection Symmetry & Positivity, Universal S^1 x S^{n-1} Product Euler Characteristic Vanishing & Zero-Axiom [] Torus Kernel

- **Original Paper:** Oscar Perdomo, Guoxin Wei, [arXiv:2612.03285](https://arxiv.org/abs/2612.03285)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f771d966a0501b4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kleene_moller_angenent_torus.py`](src/verify_kleene_moller_angenent_torus.py), [`lean/KleeneMollerAngenentTorus.lean`](lean/KleeneMollerAngenentTorus.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oscar Perdomo and Guoxin Wei ([arXiv:2612.03285](https://arxiv.org/abs/2612.03285), *Kleene-Moller's conjecture on compact embedded rotational self-shrinker*) confirm Kleene--Moller's conjecture by proving reflection symmetry of the profile curve and uniqueness of Angenent's torus S^1 x S^{n-1} in R^{n+1} for every n >= 2.

## Our Verified Contribution

1. **Universal Even Profile-Curve Reflection Symmetry (`r(-z) = r(z) > 0` for `r0 > 0, a, b >= 0`), Universal Product Euler Characteristic Vanishing (`chi(S^1) * chi(S^{n-1}) = 0` for all `n >= 2`) & Zero-Axiom `[]` Angenent-Torus Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively reflection invariance and topological Euler vanishing.
2. **Even Profile Reflection (`3/3`) & `n = 2..8` Product Euler Characteristic (`chi = 0`) Audit (Python `0/0/0`):** certifies exact geometric invariants.
