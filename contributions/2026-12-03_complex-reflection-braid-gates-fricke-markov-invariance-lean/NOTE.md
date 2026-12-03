# Universal Complex Reflection Gates from Middle Convolution: Constructive Lean 4 Universal Fricke-Markov Cubic Braid Invariance, Reflection Eigenvalue/Orthogonal-Fix Algebra & Zero-Axiom [] Orbit Kernel

- **Original Paper:** Haru Negami, [arXiv:2611.36127](https://arxiv.org/abs/2611.36127)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`874a7ccc69936059`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_complex_reflection_braid_gates.py`](src/verify_complex_reflection_braid_gates.py), [`lean/ComplexReflectionBraidGates.lean`](lean/ComplexReflectionBraidGates.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haru Negami ([arXiv:2611.36127](https://arxiv.org/abs/2611.36127), *Universal Complex Reflection Gates from Middle Convolution: Braid Dynamics and Exact Synthesis Costs*) constructs complex reflection quantum gates via multiplicative middle convolution and parametrizes the braid orbit of trace triples.

## Our Verified Contribution

1. **Universal Fricke-Markov Cubic Braid Invariance, Complex-Reflection Action & Zero-Axiom `[]` Markov-Orbit Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal invariance of the Fricke-Markov cubic `Phi(x, y, z) = x^2 + y^2 + z^2 - x*y*z` under ALL 3 Hurwitz braid/Vieta generators for arbitrary `x, y, z : Int`; (b) universal complex reflection action `R(u) = (D*zeta)*u` and `R(v) = D*v` for ALL `v perp u`; and (c) **ZERO-AXIOM `[]`** exact verification of the Markov trace orbit `(3,3,3) -> (3,3,6) -> (3,6,15) -> (6,15,87)` and `u = (1,2,2)/3` reflection.
2. **Exact `Q[i]` Order-2 & Order-4 Unitary Complex Reflection & 12-Step Fricke-Markov Orbit Audit (Python `0/0/0`):** Verifies `R^* R = I_3`, `det(R) = zeta`, `R^k = I_3` (`k = 2, 4`), and exact Fricke invariants `Phi = 0` and `Phi = 5` across 20 braid steps.
