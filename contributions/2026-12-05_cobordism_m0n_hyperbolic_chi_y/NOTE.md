# Localization, Cobordism, and Twisted chi_y-Genera of Mbar_{0,n} (arXiv:2610.37628)

- **Author:** Benjamin Ellis-Bloor (Northwestern University)
- **Core Results:**
  - **Modified `psi`-Class String & Dilaton Equations (`thm:StringEquationIntro`, `prop:DilatonEquationIntro`):** Defines `psi(L) = -c_1^Omega(L^vee)` so `psi(L otimes M) = psi(L) +_Omega psi(M)`, making the genus-zero cobordism dilaton equation clean (`(n-2) int_{Mbar_{0,n}} psi^d`) and deriving the closed indecomposable Lazard coefficient `((-1)^n / nu(n)) * (binom(2n, n)/2 - 1)` for `[Mbar_{0, n+2}]` (`prop:IndecomposableIntro`).
  - **Hyperbolic Formal Group Law Closed Formula (`thm:HyperbolicClosedFormulaIntro`, `prop:TwistedChiyM0nIntro`):** Proves the boundary kernel `1/(xbar (x +_H y)) - 1/((x +_H y) y) + 1/(xy) = -mu_2`, yielding exponential generating functions `H(z, q)` and `G(z, q)` for one-point `psi`-intersections, Keel-Manin Poincaré polynomials `P_n(z)`, and twisted `chi_y`-genera `chi_y(Mbar_{0,n}, L_1^j)` (re-proved via `C^*`-localization on `Mbar_{0,n}(P^1, 1)`).
- **Verification:** `verify_cobordism_m0n_hyperbolic_chi_y.py` + `CobordismM0nHyperbolicChiY.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
