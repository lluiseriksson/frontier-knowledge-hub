# Sweep #18144 — Pauli Transfer Matrix Spectral Recovery, CSS Three-Setting Loss & QAE Break-Even (`arXiv:2612.07634`, Cycle #1472)

- **Date:** 2026-12-08
- **Paper:** *Spectral Recovery Learning for Measurement-Free Quantum Error Correction*, `arXiv:2612.07634` (`quant-ph`)
- **Contribution:** [#16972 — `contributions/2026-12-08_spectral_recovery_qec_ptm/NOTE.md`](../contributions/2026-12-08_spectral_recovery_qec_ptm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18174` | **Lemma ID:** `LEM-2026-12-08-333316831`
- **Verification:** **CLEAN PASS** — exact Q 3-qubit bit-flip PTM mixing, ABC gate count & break-even verifier (SHA-256 `e22b14f32e41c1d7b6ea0503cfe46136e2fc721d96f1b35918525e6c1951ba41`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Bit-flip PTM diag(1,1,1-2p,1-2p) under 3-qubit majority mixing reduces logical attenuation from (1-2p)^3 to 1-6p^2+4p^3 (p_L = 3p^2-2p^3 < p on 0 < p < 1/2).
- CSS [[n,1,d]] spectral loss measures all n-1 stabilizers plus X_L,Y_L,Z_L in three fixed measurement settings independent of n.
- Depolarizing ABC counts N_2q = 4Ln(n+1), N_1q = 2[5Ln(n+1)+2(n+1)(L+1)] yield C_count and closed-form log break-even p_2q^crit bracketed by linearized forms.
