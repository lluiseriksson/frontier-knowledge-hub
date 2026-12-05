# Certified Neron-Severi Lattices, Tardigrade K3 & Mirror Splittings (arXiv:2611.41585)

- **Source:** Charles F. Doran, James M. Jones, Eric Pichon-Pharabod, and Alan Thompson, *Computational Tools for Families of Elliptic Surfaces: Neron-Severi and Mirror Symmetry*, [arXiv:2611.41585](https://arxiv.org/abs/2611.41585).
- **Domain:** Algebraic Geometry / Elliptic K3 Surfaces & Mirror Symmetry

## Core Technical Mechanism
1. **Monodromy Neron-Severi Certification (`prop:monodromy`, `prop:monodromyrestriction`):** Whenever `rho_min <= rank(NS(Y_t)) <= rho_max` satisfies `rho_min + rho_max < rank(H_2) + rank(Trv)` and the monodromy on `Trv^\perp \otimes Q` contains an irreducible subrepresentation `V` of dimension `rank(H_2) - rho_min`, dimension counting forces `V \cap (NS^\perp \otimes Q) != 0`, hence `NS(Y_t) = V^\perp \cap H_2` cleanly of rank `rho_min`. For K3 surfaces (`rank(H_2) = 22`, `rho_max <= 20`), `22 - rho_max >= 2` permits step-1 inductive subfamily descent without computing upper period bounds.
2. **Tardigrade Feynman Integral Certification (`sec:tardigrade`):** Explicit conic-splitting divisor intersections yield lower bound `11` (`MW` rank `2`); switching to the `2 I_4 + I_2` fibration gives `rank(Trv) = 2 + 3 + 3 + 1 = 9`, `rank(Trv^\perp) = 13`, and a certified `11`-dimensional irreducible monodromy representation `V`, proving `rank(NS) = 11` cleanly (`11 + 11 = 22 < 31`).
3. **K3 Euler-Partition & 18 Tyurin Mirror Splittings (`def:allowable`, `thm:mirror`):** Every K3 elliptic splitting obeys `e(Y_1) + e(Y_2) = 24` with monodromy shear `e(Y_1) - 12 = -K_{V_1}^2`. Explicit Weierstrass families (`D_{16}`, `E_8 E_8`, `A_{17}`, `D_{16} A_1`, `E_7 D_{10}`) preserve Kodaira Euler totals `24` and Shioda-Tate ranks `rho >= rank(Trv)`.
4. **Coupling Group Non-Invariance (`cor:coupling1`-`cor:coupling3`):** Even sharing mirror pair `(L, I)` or `(L^\vee, pi)`, different birational Tyurin models can flip `Q(L) = 0` (`(-1, 1)`) vs `Z` (`(0, 0)`), `MW` rank `1` can surject onto `Q(Gamma) = 0`, and torsion `Q(L) = Z/4Z` can differ from `Q(Gamma) = Z/2Z`.

## Files
- `verify_k3_elliptic_ns_mirror_gluing.py`: zero-float exact verification of monodromy pigeonhole inequalities, Tardigrade K3 trivial lattice rank & Weierstrass invariants, Kodaira Euler sums = 24 across Appendix A families, and allowable splitting determinant matrices.
- `K3EllipticNsMirrorGluing.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
