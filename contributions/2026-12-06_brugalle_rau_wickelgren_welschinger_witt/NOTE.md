# Welschinger-Witt Invariants and Quadratic Gromov-Witten Theory on Rational del Pezzo Surfaces

- **arXiv:** [2509.04172](https://arxiv.org/abs/2509.04172)
- **Authors:** Erwan Brugalle, Johannes Rau, Kirsten Wickelgren
- **Domain:** Real & Enriched Algebraic Geometry, A^1-Homotopy Theory & Enumerative Geometry
- **Theorem Target (`#1058`):** Theorems `thm:intro:P2`, `thm:dP6`, and Triangle Recipe `V_d` (*Welschinger--Witt invariants*)

## Core Results Captured

1. **Construction of `\beta`-Integral Welschinger-Witt Invariants `\mathbb{V}_d`:**
   Uses Welschinger's signed curve-count recurrence over `\R` and Serre's free `W(k)`-basis `(\beta_0, ..., \beta_m)` (`m = \lfloor n/2 \rfloor`) of degree-`n` Witt invariants `\mathrm{Inv}_k(n)` (elementary symmetric polynomials in multiquadratic trace forms) to lift `\mathrm{Wel}_{P^2_\R}(d; s)` uniquely into a `\beta`-integral invariant `\mathbb{V}_d` via the difference triangle `(right - above)/2` (yielding e.g. `\mathbb{V}_4 = 8\beta_1 + 2\beta_2 + \beta_3` for degree `4`).
2. **Equality of Welschinger-Witt and Quadratic Gromov-Witten Invariants on `\P^2` (Theorem `thm:intro:P2`):**
   Extends Levine-Kass-Wickelgren's quadratic Gromov-Witten invariants `Q_{X,D,K}(A) \in W(K)` to non-perfect fields (`char != 2, 3`), shows unramifiedness away from bad-reduction primes `{2, 3}`, and proves `Q_{P^2, d, K}(A) = \mathbb{V}_{d, K}(A)` for EVERY etale algebra `A \in \mathrm{Et}_{3d-1}(K)` over any field `K` (`char(K) != 2, 3`).
3. **Proof for All `k`-Rational del Pezzo Surfaces of Degree `>= 6` (Theorem `thm:dP6`):**
   Combining the quadratic Abramovich-Bertram formula with tropical floor-diagram multiquadratic multiplicities proves the conjectured Welschinger-Witt = quadratic Gromov-Witten equality for ALL `k`-rational del Pezzo surfaces of degree `>= 6` (`n_1 + ... + n_r <= 3`).

## Verification Artifacts

- `verify_brugalle_rau_wickelgren_welschinger_witt.py`: Zero-float stdlib Python check verifying (1) the exact Serre `\beta`-basis transition matrix `M_{s,k} = binom(m-s, k) * 2^k` over `W(\R) \cong Z`, inverting `(0, 16, 40, 80, 144, 240)` via the difference triangle `(a_{j+1}-a_j)/2` to recover `V_4 = 8\beta_1 + 2\beta_2 + \beta_3`, and verifying Welschinger's `P^2` degrees `d = 1..4` (`Wel_{P^2}(d; s)`), and (2) `dP_6` floor diagram poset sizes `3d_0 - d_1 - d_2 - d_3 - 1` (`DP6.tex` Def. `def fd`).
- `BrugalleRauWickelgrenWelschingerWitt.lean`: Lean 4.36.0 formalization of 20 Serre rank `floor(n/2) + 1`, degree-`3d-1` point-constraint, and floor-diagram tree Euler identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
