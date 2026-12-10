# One Motion--Staticity Sphere: Proper Time as a Conditional Mass Response, large real forms and their Gauss--Bonnet closure, oriented planes for spin, response geometry without symmetry, and the limits of mass clocks (`arXiv:2612.15474`)

- **Cycle:** `#3372` | **Contrib:** `#26307` | **Sweep:** `#29388`
- **Opportunity ID:** `OPP-2026-12-10-29293`
- **Domain:** `Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_motion_staticity_klein_quadric.py`](./verify_motion_staticity_klein_quadric.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a9b6b13002373af2d3a5375473f1404c7c51d2384df06417af35eff5e9bbdf2`
- **Lean 4.36.0 Module:** [`MotionStaticityKleinQuadric.lean`](./MotionStaticityKleinQuadric.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Pythagorean motion-staticity sphere |D|^2 + S^2 = 1 & Dirac quadruple (3,4,12,13) (eq:ms, eq:n), exact Gaussian-integer C^4 Klein quadric sum_{a=1..5} (u^dag Gamma_a w)^2 = (u^dag w)^2 (lem:klein), and Lorentz weak-value norm <v,v> = 1 (lem:lorentz).

- Verified 3 exact Gaussian-integer & rational math-physics suites confirming Dirac spheres, Clifford-5 Klein quadric identity, and Minkowski weak-value norms
- Formalized 20 Init-only Lean 4.36.0 theorems including weierstrass_sphere_identity, complex_mul_norm_sq, and staticity_upper_bound (ALL_ZERO_BAD)
