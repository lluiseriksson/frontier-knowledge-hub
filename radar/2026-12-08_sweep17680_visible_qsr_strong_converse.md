# Sweep #17680 — Strong Converse for Visible Ensemble-Source Quantum State Redistribution (`arXiv:2612.07895`, Cycle #1453)

- **Date:** 2026-12-08
- **Paper:** *Strong converse for visible ensemble-source quantum state redistribution*, `arXiv:2612.07895` (`quant-ph`)
- **Contribution:** [#16533 — `contributions/2026-12-08_visible_qsr_strong_converse/NOTE.md`](../contributions/2026-12-08_visible_qsr_strong_converse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-17710` | **Lemma ID:** `LEM-2026-12-08-333316812`
- **Verification:** **CLEAN PASS** — exact Q Renyi conjugate involution, [2/3,1) threshold & purified chain verifier (SHA-256 `0a8adc5b3b4bc67592b33c5234fb607a4943a5d538ee40c311bca019c4098aa9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Renyi conjugate involution `beta = alpha/(2*alpha - 1)` satisfies `1/alpha + 1/beta = 2`, `alpha >= 2/3 <-> beta <= 2`, and `(beta - 1)(2*alpha - 1) = 1 - alpha`.
- Strong subadditivity `S(C|B) >= S(C|BX)` collapses the `2q + c` bound and yields purified limit `S(RX|B) - S(RX|CB) = S(C|B) + S(C|AX)` as `alpha -> 1^-`.
- Exponential fidelity decay `F_n <= 2^{-Kn}` holds cleanly across all three faces `(2q+c, q+c+e, q+e)` outside Proposition 1's achievable region.
