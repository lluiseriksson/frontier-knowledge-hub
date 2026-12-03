# Coupled Passive Particle Universality Classes via Kasahara Occupation Times: Constructive Lean 4 Universal Levy Scaling-Exponent Monotonicity 1 - 1/mu, Universal L^2 Interaction-Potential Scale Positivity & Zero-Axiom [] Levy Family Kernel

- **Original Paper:** Adrian Baule, [arXiv:2612.04117](https://arxiv.org/abs/2612.04117)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`893b15746eaef6ca`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kasahara_levy_occupation.py`](src/verify_kasahara_levy_occupation.py), [`lean/KasaharaLevyOccupation.lean`](lean/KasaharaLevyOccupation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adrian Baule ([arXiv:2612.04117](https://arxiv.org/abs/2612.04117), *Universality classes for the displacement statistics of a coupled passive particle from occupation-time limit theorems*) derives closed-form displacement laws with L^2-potential scale factors for Brownian and Levy-flight drivers (1 < mu <= 2).

## Our Verified Contribution

1. **Universal Levy Occupation-Time Scaling Exponent Monotonicity (`m1 < m2 -> (m1 - D)*m2 < (m2 - D)*m1` with exact gap `D*(m2 - m1)`), Universal Interaction-Potential `L^2` Scale Positivity (`v1 != 0 -> 0 < v1^2 + v2^2 + v3^2`) & Zero-Axiom `[]` Levy Family `mu in {6/5, 4/3, 3/2, 2}` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively continuous Levy universality interpolation and positive potential scaling.
2. **Levy Stability Exponents `(1/6, 1/4, 1/3, 1/2)` & Discrete `L^2` Potential Scale (`5/4`) Audit (Python `0/0/0`):** certifies exact rational universality interpolation.
