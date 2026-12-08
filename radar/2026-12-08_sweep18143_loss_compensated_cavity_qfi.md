# Sweep #18143 — Loss-Compensated Cavity Input-Output Unitarity, Saturated Loop Noise & QFI Threshold (`arXiv:2612.07838`, Cycle #1471)

- **Date:** 2026-12-08
- **Paper:** *Loss-Compensated Cavities for Quantum-Limited Precision Measurement: Linewidth Narrowing and Sensitivity Analysis*, `arXiv:2612.07838` (`quant-ph`)
- **Contribution:** [#16971 — `contributions/2026-12-08_loss_compensated_cavity_qfi/NOTE.md`](../contributions/2026-12-08_loss_compensated_cavity_qfi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18173` | **Lemma ID:** `LEM-2026-12-08-333316830`
- **Verification:** **CLEAN PASS** — exact Q[i] Bogoliubov unitarity, plateau C_L & QFI critical threshold verifier (SHA-256 `38151339a3ce590a7f82db5dec10f09eb986e7486191329402a2abb7f6835533`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Auxiliary-port feedback kappa_eff = k0+k1-(sqrt(G)e^{i phi}+1)/(sqrt(G)e^{i phi}-1)*k2 preserves exact output commutation |M1|^2+|M0|^2-|Mb|^2 = 1.
- Injected amplifier noise coefficient C_L = (G-1)k1*k2/|sqrt(G)e^{i phi}-1|^2 saturates at finite floor k1*k2 as G -> inf instead of scaling with gain.
- Dispersive shift QFI scales as 1/kappa_eff^2, strictly outperforming passive cavities iff |kappa_eff| < (k0+k1)*sqrt(N_p/N_0).
