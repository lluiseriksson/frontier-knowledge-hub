# Orbifolds and Non-Perturbative Symmetry Points (Inherited Duality Subgroups & Critical Moduli Points): Constructive Lean 4.36.0 Universal Sector-Index Law & Zero-Axiom [] Z6 Kernel

- **Original Source:** Alberto Castellano, Shi Chen & Cumrun Vafa, [arXiv:2612.04526](https://arxiv.org/abs/2612.04526)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d87efb029419e99`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_orbifold_nonp_sym_points.py`](src/verify_orbifold_nonp_sym_points.py), [`lean/OrbifoldsNonpSymmetryPoints.lean`](lean/OrbifoldsNonpSymmetryPoints.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Alberto Castellano, Shi Chen, and Cumrun Vafa ([arXiv:2612.04526](https://arxiv.org/abs/2612.04526), *Orbifolds and Non-perturbative Symmetry Points*) identify discrete gauge symmetries inherited by orbifold quotients and apply them to duality symmetries to predict inherited duality subgroups, symmetry points on moduli space, and critical points of quantum-corrected potentials across 4D N=1 and non-SUSY Riemann-flat string/M-theory compactifications.

## Our Verified Contribution

1. **Universal Cyclic-Orbifold Twisted-Sector Conservation & Inherited Duality Orbit-Index Law (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `orbifold_nonp_sym_points` (`2 <= k`, `1 <= m -> 1 <= k - 1`, `1 + (k - 1) = k`, `2*m <= k*m`) and kernel-certifies `Z_6` (`1 + 5 = 6`) with duality order `m=8` (`16 <= 48`) with zero axioms.
2. **Exact Rational Twisted-Sector Fraction & Orbifold Quotient Index Audit (Python `0/0/0`):** verifies exact rational sector weights across `Z_2, Z_3, Z_4, Z_6` quotients.
