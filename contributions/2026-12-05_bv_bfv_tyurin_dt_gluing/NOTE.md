# BV-BFV Geometry and Donaldson-Thomas Theory (arXiv:2612.00032)

- **Source:** Nima Moshayedi, *BV--BFV Geometry and Donaldson--Thomas Theory*, [arXiv:2612.00032](https://arxiv.org/abs/2612.00032).
- **Domain:** Algebraic Geometry / Derived Symplectic & DT Theory

## Core Technical Mechanism
1. **Tyurin Derived Gluing & Shifted Symplectic Reduction (Thm A):** For a Tyurin-type union `Y_0 = X_0 \cup_D X_1` along a smooth anticanonical surface `D`, derived restriction `M_{Y_0} -> M_{X_0} x^R_{M_D} M_{X_1}` is an equivalence, endowing `M_{Y_0}` with a `(-1)`-shifted symplectic (d-critical) structure from `0`-shifted boundary phase space `M_D`.
2. **Degree-Zero DT Series & Quintic Check (Thm B / `ex:quintic`):** Normal torus symmetry excludes perfect punctual subschemes supported on the double locus `D`, giving generating series `M(-q)^(chi(X_0) + chi(X_1) - 2 chi(D))`. Both small resolutions of the quintic degeneration yield `-56 + (4 - 100) - 48 = -200` and `4 + (-56 - 100) - 48 = -200`, matching `c_3(Y_5) = -200`.
3. **Toric Straight-Crossing Gluing & Conifold Series (Thm C / `ex:conifold`):** Equivariant specialization bijects `Hilb(Y)^T` onto `Hilb_perf(Y_0)^T` via `T`-fixed subschemes crossing `D` straight, recovering `M(-q)^2 \prod_{k>=1} (1 - (-q)^k Q)^k` with boundary weight `e(T_xi Hilb(D))`.
4. **MNOP Vertex Rational Reconciliation (`rem:vertex`):** At a straight node with partition `lambda`, the local vertex sums from `X_0` (`T_lambda(b,c)/(1-a)`) and `X_1` (`T_lambda(b,c)/(1-a^-1)`) add identically to `T_lambda(b,c)` via `1/(1-a) + 1/(1-a^-1) = 1`.

## Files
- `verify_bv_bfv_tyurin_dt_gluing.py`: zero-float SymPy/integer verification of smooth quintic & quartic Chern classes, both small resolutions giving exponent `-200`, exact MacMahon `M(-q)^(-200)` series to `q^8`, resolved conifold series to `(q^6, Q^3)`, and exact MNOP vertex cancellation over `Q(a,b,c)`.
- `BvBfvTyurinDtGluing.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
