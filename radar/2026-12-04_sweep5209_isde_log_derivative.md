# Sweep #5209 — Logarithmic Derivatives & Fully Labeled ISDEs (`arXiv:2612.04987`, Cycle #398)

- **Date:** 2026-12-04
- **Paper:** *Logarithmic Derivatives, Conditional Densities, and Fully Labeled ISDEs*, `arXiv:2612.04987` (`math.PR`)
- **Contribution:** [#5064 — `contributions/2026-12-04_isde_log_derivative/NOTE.md`](../contributions/2026-12-04_isde_log_derivative/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5234` | **Lemma ID:** `LEM-2026-12-04-333315758`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `d229b277c6e313d26208c654a63d7c49084ac7908a388e64bf2a4d2fe5c64212`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact finite-N log-gas Vandermonde drift conservation sum_i d_i = 0, virial identity beta*N(N-1)/2, and S_N permutation invariance of |Delta_N|^2 across N=3,4,5.
Verified L^p Fisher-Sobolev chain-rule equivalence, discrete Holder contradiction at critical q = 1 + beta (Lem. log-derivative-critical-exponent), and squared-Bessel collision dimension bridge delta = 1 + beta.
Verified Airy_beta counterterm identity 2*s^2/(x+s^2) - 2 = -2*x/(x+s^2), Janossy simplex normalization, carre du champ Cauchy-Schwarz polarization, and 20 constructive Lean 4.36.0 theorems (0 Classical.choice).
