# Sweep #5172 — Nonradial Exponential Bergman Spaces (`arXiv:2612.05630`, Cycle #361)

- **Date:** 2026-12-04
- **Paper:** *Bergman kernel estimates and boundary densities for nonradial exponential Bergman spaces on the unit ball*, `arXiv:2612.05630` (`math.FA`)
- **Contribution:** [#5026 — `contributions/2026-12-04_nonradial_exponential_bergman/NOTE.md`](../contributions/2026-12-04_nonradial_exponential_bergman/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5197` | **Lemma ID:** `LEM-2026-12-04-333315721`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Q(i) complex Hessian, projection & scaling verifier (SHA-256 `de6f23c53d45a11a011c470376ead2b1be432cc915690fc4525b7676e78d5166`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified H_{phi_beta}(z) normal/tangential decomposition, complementary orthogonal projections P(z), Q(z) over Q(i), exact inverse H*H^-1=I_n, and determinant exponent N_beta=n*(beta+1)+1 across 12 matrix systems.
- Verified Lemma Dphi-volume exponent (30 pairs), Lemma delta-comparison bound 2*rho0+2*rho0^2 <= 12/25 < 1/2, and product-weight alpha > -beta*gamma threshold with O(delta^beta) relative errors (18 checks).
- Verified kernel L^p exponent N_beta*(1/p-1), volume ratio x^{-2*N_beta/beta}, and Fock Gaussian boundary density scaling c^n across 129 checks.
