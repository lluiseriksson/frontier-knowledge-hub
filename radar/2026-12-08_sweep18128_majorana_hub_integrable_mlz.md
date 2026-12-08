# Sweep #18128 — Integrable Multitime Landau-Zener Majorana Hub Family (`arXiv:2612.07973`, Cycle #1456)

- **Date:** 2026-12-08
- **Paper:** *Integrable Landau-Zener Hamiltonians of Majorana fermions*, `arXiv:2612.07973` (`cond-mat.stat-mech`)
- **Contribution:** [#16956 — `contributions/2026-12-08_majorana_hub_integrable_mlz/NOTE.md`](../contributions/2026-12-08_majorana_hub_integrable_mlz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18158` | **Lemma ID:** `LEM-2026-12-08-333316815`
- **Verification:** **CLEAN PASS** — exact Q(i) 8x8 Clifford matrix algebra + N=2 MLZ commutativity verifier (SHA-256 `70fbe7fc5da423258bf67ce993af0101e80dd1c3545c98ad027de5c89bb47c91`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Clifford bilinear relations `A_j^2 = beta_j^2`, `D_j^2 = D_0^2 = 1`, `D_j D_0 = A_j V_j`, and total parity symmetry `[H_mu, X] = 0`.
- Reflection identity `r_j K(z,w) - K(z,w) = -2*A_j*E_j(z)*E_j(w)` produces symmetric triple products `[K(z,w), P(u)]` and `[K(z,w), W] = [P(z), F(w)]`.
- Antisymmetric Majorana cancellations prove `[H_mu(tau), H_nu(tau)] = 0` for all `N >= 2` (explicitly verified in exact Q(i) 8x8 matrices for `N=2`).
