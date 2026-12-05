# Sweep #9784 — Hyperbolic Formal Group Law, Equivariant Localization, and Twisted chi_y-Genera on Mbar_{0,n} (`arXiv:2610.37628`, Cycle #677)

- **Date:** 2026-12-05
- **Paper:** *Localization, cobordism, and twisted chi_y-genera of Mbar_{0,n}*, `arXiv:2610.37628` (`Algebraic Cobordism & Moduli of Curves / Enumerative Geometry`)
- **Contribution:** [#9400 — `contributions/2026-12-05_cobordism_m0n_hyperbolic_chi_y/NOTE.md`](../contributions/2026-12-05_cobordism_m0n_hyperbolic_chi_y/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9814` | **Lemma ID:** `LEM-2026-12-05-333316036`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_cobordism_m0n_hyperbolic_chi_y.py`, `-W error`, 103 exact FGL/Keel-Manin/Lazard/signature checks, sha256 `1142a969af7378d02fa6e617a7e59fbe3c8bfbf73aff8656d02e076de87b930c`) + Lean 4.36.0 (`CobordismM0nHyperbolicChiY.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1142a969af7378d02fa6e617a7e59fbe3c8bfbf73aff8656d02e076de87b930c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Modified `psi`-class coordinates (`Prop. NewStringEquation`, `Prop. DilatonEquationIntro`): defining `psi(L) = -c_1^Omega(L^vee)` yields an unperturbed genus-zero dilaton equation `(n - 2) int psi^d` in integral algebraic cobordism and gives an exact Lucas-divisible formula for `u_{n-1}` in `[Mbar_{0,n+2}]`.
Hyperbolic FGL boundary collapse (`Eq. HyperbolicSimplification`, `thm:HyperbolicClosedFormulaIntro`): under `x +_H y = (x + y + mu_1 x y)/(1 + mu_2 x y)`, the boundary three-term kernel simplifies identically to `-mu_2`, solving one-point `psi`-intersections globally via `H(z, q)` and Lorentz `arcsinh` series.
Twisted Hirzebruch `chi_y`-genera & Keel-Manin recovery (`Prop. TwistedChiyM0nIntro`): derives closed generating functions `G(z, q)` for `chi_y(Mbar_{0,n}, L_1^j)` (specializing to twisted signatures at `y = 1` and Poincare polynomials `P_n(z) = chi_{-z}` via Getzler-Manin).
Equivariant cobordism localization (`thm:LocalizationIntro`): re-derives all one-point intersections purely from the vanishing of negative powers of equivariant `t` in `dE/dq * E(t_bar, q)/t_bar` on `Mbar_{0,n}(P^1, 1)`.
