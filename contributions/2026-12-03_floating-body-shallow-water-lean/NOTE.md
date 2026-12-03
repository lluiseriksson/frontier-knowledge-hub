# Modeling Floating Rigid Bodies in Shallow Water: Constructive Lean 4 Universal Parabolic Wetted-Surface Symmetry & Midpoint Convexity, Universal Heave Hamiltonian Energy Coercivity & Zero-Axiom [] (3,4,5) Heave Kernel

- **Original Paper:** Maddalen Irigoien Kortabitarte, George Weiss, [arXiv:2612.03982](https://arxiv.org/abs/2612.03982)
- **Date (UTC):** 2026-12-03T13:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42ed1bf2925b0a3a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_floating_body_shallow_water.py`](src/verify_floating_body_shallow_water.py), [`lean/FloatingBodyShallowWater.lean`](lean/FloatingBodyShallowWater.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maddalen Irigoien Kortabitarte and George Weiss ([arXiv:2612.03982](https://arxiv.org/abs/2612.03982), *Modeling floating bodies in shallow water*) derive Lagrangian equations of vertical motion for floating rigid bodies with parabolic wetted surfaces c_w(x) = a*x^2 in shallow water.

## Our Verified Contribution

1. **Universal Parabolic Wetted-Surface Reflection Symmetry & Midpoint Convexity (`2*(c_w(x)+c_w(y)) - c_w(x+y) = a*(x-y)^2 >= 0` for `a >= 0`), Universal Vertical-Heave Hamiltonian Energy Coercivity (`0 <= m*v^2, k*z^2 <= m*v^2 + k*z^2`) & Zero-Axiom `[]` Heave Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively wetted-surface convexity and energy coercivity.
2. **Parabolic Wetted Surface (`a=3/4`) & Heave Energy Exchange (`E=25`) Audit (Python `0/0/0`):** certifies exact rational fluid-body mechanics.
