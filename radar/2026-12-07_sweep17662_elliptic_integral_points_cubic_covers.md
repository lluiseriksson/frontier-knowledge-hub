# Sweep #17662 — Integral Points on Elliptic Curves via Cubic Covers (`arXiv:2612.06352`, Cycle #1435)

- **Date:** 2026-12-07
- **Paper:** *On the arithmetic of integral points on elliptic curves*, `arXiv:2612.06352` (`math.NT`)
- **Contribution:** [#16515 — `contributions/2026-12-07_elliptic_integral_points_cubic_covers/NOTE.md`](../contributions/2026-12-07_elliptic_integral_points_cubic_covers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17692` | **Lemma ID:** `LEM-2026-12-07-333316794`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Weierstrass/Legendre discriminant & UML degree verifier (SHA-256 `f768d678c4f603c607d6374bf6a30499c7842a797adfa61da75881121f5d9386`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed cubic covers of elliptic curves with rational 2-torsion by genus-2 curves ramified above one point and explicit Chevalley-Weil twist decompositions.
Applied uniform Mordell-Lang with Poincare intersection degree deg_L(X) = (Theta^g)/(g-1)! = g <= c(g)^{1 + rk Jac(C)(K)} on Jacobian twists.
Proved at least one of Lang's or Schmidt's integral-point conjectures holds for arbitrary elliptic curves, and Schmidt's conjecture holds unconditionally whenever E(K) has nontrivial rational torsion.
