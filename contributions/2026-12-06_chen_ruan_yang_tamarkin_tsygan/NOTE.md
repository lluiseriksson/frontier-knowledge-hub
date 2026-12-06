# Full Tamarkin-Tsygan Calculus of Iyudu-Shkarin's Non-Monomial Koszul Algebra

- **arXiv:** [2509.12984](https://arxiv.org/abs/2509.12984)
- **Authors:** Jun Chen, Xiabing Ruan, Jia Yang
- **Domain:** Homological Algebra, Noncommutative Geometry & Algebraic Morse Theory
- **Theorem Target (`#1049`):** Minimal Koszul Complex `Prop: minimal resolution of A`, Algebraic Morse Comparison `thm:Comparision from K to B`, and `cor: sub Witt of HH` (*A Computation of the Tamarkin--Tsygan Calculus*)

## Core Results Captured

1. **Minimal Two-Sided Koszul Resolution & Global Dimension `4 > 3`:**
   For the Iyudu-Shkarin counterexample `A = k<x, y, z> / (x^2 + yx, xz, zy)` to Polishchuk-Positselski's conjecture (`3` generators, Koszul, global dimension `4`), constructs the explicit two-sided minimal free resolution `0 -> A \otimes V_4 \otimes A -> ... -> A \otimes A -> A -> 0` with `dim V_\bullet = (1, 3, 3, 2, 1)` and Grobner basis `{x y^n x + y^{n+1}x, xz, zy}`.
2. **Complete Tamarkin-Tsygan Calculus via Algebraic Morse Theory:**
   Constructs homotopy comparison maps between the Koszul resolution and the bar resolution via algebraic Morse theory, proving all cup products on `HH^*(A)` vanish outside the unit while yielding explicit closed formulas for `HH_*(A)`, `HH^*(A)`, cap products, and Connes' differential `B`.
3. **Semidirect Witt Algebra `W(0,0)^+` Inside Gerstenhaber Cohomology (Corollary `cor: sub Witt of HH`):**
   Although the Gerstenhaber bracket exhibits intricate non-monomial behavior, `(HH^*(A), [-,-])` contains non-negative and positive Witt subalgebras `{L_n}_{n >= 0}` (`L_n = B^{-1}(n)`) and `{L'_n}_{n >= 1}` as well as the positive semidirect Witt-tensor-density Lie algebra `W(0,0)^+ = span{L_n, I_n}_{n >= 1}` (`[L_n, L_m] = (m-n) L_{m+n}`, `[L_n, I_m] = m I_{m+n}`).

## Verification Artifacts

- `verify_chen_ruan_yang_tamarkin_tsygan.py`: Zero-float stdlib Python check verifying (1) exact Grobner basis normal-form reduction `{x y^n x + y^{n+1} x, xz, zy}` and word multiplication associativity up to degree 5, (2) exact Koszul complex differential identities `d_1 o d_2 = 0`, `d_2 o d_3 = 0`, `d_3 o d_4 = 0` in `A \otimes_k V_\bullet \otimes_k A` (`chi = 1 - 3 + 3 - 2 + 1 = 0`), and (3) exact `W(0,0)^+` Witt / tensor-density Gerstenhaber Jacobi identities and `B^{-1}(n)` derivation brackets.
- `ChenRuanYangTamarkinTsygan.lean`: Lean 4.36.0 formalization of 20 Koszul Euler alternating sums `1 + 3 + 1 = 3 + 2`, global dimension `4 > 3`, and Witt grading identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
