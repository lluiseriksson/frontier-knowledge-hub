# Sweep #6061 — Projection Discrepancy of Unital Quantum Channels (`arXiv:2403.11454`, Cycle #431)

- **Date:** 2026-12-05
- **Paper:** *Projection discrepancy and collective tests for unital quantum channels*, `arXiv:2403.11454` (`math.QA`)
- **Contribution:** [#5885 — `contributions/2026-12-05_quantum_channel_discrepancy/NOTE.md`](../contributions/2026-12-05_quantum_channel_discrepancy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6086` | **Lemma ID:** `LEM-2026-12-05-333315791`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `ea5514ea64bf69b5c5b3ea821ee443ecb36eeea68707ba626c0bbabf32df4792`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified sharp dimension constant K_n brackets against the harmonic envelope across n in {2, 4, 6, 8, 16, 32, 64} and proved 1/(4k) < d_k^2 < 1/(4(k-1)) by exact rational squaring.
Exhaustively verified extremal signed-increment channels Psi_4/Psi_6 across all nonempty subsets (delta = 1/n, lambda = K_n/n) and checked balanced block channel endpoints 1 - (floor(n/2)/n)^k.
Exhaustively verified all 225 nonzero subset pairs of B_rho^{tensor 2} for rho in {1/5, 3/5, 4/5} (attaining delta_2 = 0.39 vs delta_1 = 0.30 at rho=0.6 with eps_k = 0.15) and formalized 20 zero-axiom Lean 4.36.0 theorems.
