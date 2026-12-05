# Sweep #9304 — Factorization-Free Grothendieck & Adams Riemann-Roch via Spanier-Whitehead Duality (`arXiv:2611.41601`, Cycle #651)

- **Date:** 2026-12-05
- **Paper:** *The Riemann--Roch theorem as a consequence of duality*, `arXiv:2611.41601` (`Algebraic Geometry & Motivic Homotopy Theory / K-Theory`)
- **Contribution:** [#8970 — `contributions/2026-12-05_duality_riemann_roch_adams_todd/NOTE.md`](../contributions/2026-12-05_duality_riemann_roch_adams_todd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9334` | **Lemma ID:** `LEM-2026-12-05-333316010`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_duality_riemann_roch_adams_todd.py`, `-W error`, 566 exact rational/SymPy checks, sha256 `c8c5c3506333b2380dfccc405fb9964359a323a130dd855fecf384930e0e1ceb`) + Lean 4.36.0 (`DualityRiemannRochAdamsTodd.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c8c5c3506333b2380dfccc405fb9964359a323a130dd855fecf384930e0e1ceb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Factorization-free Spanier-Whitehead pushforward (`prop:sw`, `lem:transpose`): `DX = p_# Th_X(-T_X)` transfers `f_*` to precomposition `D(f)^*` on `E(DY)`, making any spectrum map `phi: E -> F` commute on duals purely by associativity.
Thom orientation factor `T_x(T_f)` (`lem:virtual-thom`, `thm:coefficients`): `phi(t^E(xi)) = T_x(-xi) * t^F(xi)` twists Poincare duality by `T_x(T_X)`, giving `phi(f_*^E alpha) = f_*^F(T_x(T_f) phi(alpha))` without embedding `X -> P^n_Y`.
Todd class recovery for GRR (`cor:classical`): for `ch: KGL_Q -> H_Q`, `ch(1 - [L^vee]) = 1 - e^{-x}` produces `Td(x) = x/(1 - e^{-x}) = 1 + x/2 + sum_{k>=1} B_{2k}/(2k)! x^{2k}` and curve HRR `chi(C, L) = deg L + 1 - g`.
Adams cannibalistic inverse (`cor:adams`): for `Psi^j: KGL[1/j] -> KGL[1/j]`, `Theta_j(t) = t/(1 - (1-t)^j)` satisfies `Theta_j(1 - z) * B_j(z) = 1` with `B_j(z) = (1-z^j)/(1-z)` in `Z[z, z^{-1}]` and `B_j(1) = j`.
