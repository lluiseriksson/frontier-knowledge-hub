# Sweep #30372 — An efficient quantum Fourier transform over the symmetric group (`arXiv:2612.17325`, Cycle #3466)

- **Date:** 2026-12-11
- **Paper:** *An efficient quantum Fourier transform over the symmetric group*, `arXiv:2612.17325` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27221 — `contributions/2026-12-11_symmetric_group_qft_amp/NOTE.md`](../contributions/2026-12-11_symmetric_group_qft_amp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30277` | **Verifier SHA-256:** `43c65c90faa44f7142c5fa2e319de54e92188a3bef58b1bb6bb7468eafc58b03`
- **Verification:** **CLEAN PASS** — `python -W error verify_symmetric_group_qft_amp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SymmetricGroupQftAmp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q symmetric-group QFT suites confirming S_1..S_5 Plancherel sums, exhaustive 24-element S_4 cycle factorization, and S_3 braid/Schur orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including plancherel_s5, gate_exponent_improvement_n_ge_2, and amplitude_amp_quadratic_advantage (ALL_ZERO_BAD)
