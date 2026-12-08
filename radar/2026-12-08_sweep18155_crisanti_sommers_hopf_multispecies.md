# Sweep #18155 — Multi-Species Crisanti-Sommers = Hopf Equivalence, Inverse-Square Transform & Field Absorption (`arXiv:2612.07384`, Cycle #1483)

- **Date:** 2026-12-08
- **Paper:** *The convex structure of the Crisanti--Sommers formula for multi-species spin glasses*, `arXiv:2612.07384` (`math.PR`)
- **Contribution:** [#16983 — `contributions/2026-12-08_crisanti_sommers_hopf_multispecies/NOTE.md`](../contributions/2026-12-08_crisanti_sommers_hopf_multispecies/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18185` | **Lemma ID:** `LEM-2026-12-08-333316842`
- **Verification:** **CLEAN PASS** — exact Q lambda-admissibility, Abel CS-to-Hopf cancellation & finite-horizon verifier (SHA-256 `f5d65a878dd024bed13d5382027167b9a8df51278e8890dc13fa2bf4ac9d6db0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Discrete Abel/Stieltjes summation proves xi(lambda) - int_0^1 (xi_lambda o Phi)'(a) zeta([0,a]) da = int_0^1 xi(p(r)) dr identifying Crisanti-Sommers with Hopf without convexity of xi.
- Inverse-square change of variables G'(x) = 1/(2 Delta(x)^2) telescopes exactly to b - 2 int_{G(x)}^T eta([0,y]) dy = Delta(x)^(-1) and preserves horizon shift b' = b + 2 Delta.
- Fenchel duality (t*xi)*(t grad xi(x)) = t*theta(x) and spherical field translation q + h^2/2 map unique Hopf optimizers cleanly to CS maximizers.
