# Sweep #18200 — Torus Kinetic Energy 4th-Order Gradient Expansion (`arXiv:2612.07447`, Cycle #1528)

- **Date:** 2026-12-08
- **Paper:** *Gradient expansion of the kinetic energy functional on the torus*, `arXiv:2612.07447` (`Quantum Many-Body / Semiclassical & Density Functional Theory (math-ph, math.AP)`)
- **Contribution:** [#17028 — `contributions/2026-12-08_torus_kinetic_gradient_expansion/NOTE.md`](../contributions/2026-12-08_torus_kinetic_gradient_expansion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18230` | **Lemma ID:** `LEM-2026-12-08-333316887`
- **Verification:** **CLEAN PASS** — python -W error verify_torus_kinetic_gradient_expansion.py -> CHECKS=39/39, OVERALL: ALL PASS; lean -DwarningAsError=true TorusKineticGradientExpansion.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a4234863988d23ce212fb5d0993551246aecebd41a96bf5d04c380a18e8e550a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact free Fermi gas Legendre transform duality w*rho - p(w) = (1/10)*w^{5/2}/pi^2 = c_TF * rho^{5/3} via 1/6 - 1/15 = 1/10
Exact rational power-series inversion of Lindhard response D(z) matching G(z) = 1 + z^2/3 + 8*z^4/45 through O(z^4) and exact 104/945 * z^6 error term
Exact linear-response coefficient derivation of 1/9 von Weizsacker (1/3 z^2) and Hodges 1/(450 c_TF) (8/45 z^4) plus Sobolev exponent s >= 3 - theta
