# Sweep #22170 — Performance and Security Analysis of Noise-Aware Sequential Quantum Secret Sharing Using Single-Qudit Systems (`arXiv:2612.10861`, Cycle #2383)

- **Date:** 2026-12-09
- **Paper:** *Performance and Security Analysis of Noise-Aware Sequential Quantum Secret Sharing Using Single-Qudit Systems*, `arXiv:2612.10861` (`Single-Qudit Sequential Quantum Secret Sharing & Depolarizing Channels (quant-ph, cs.CR)`)
- **Contribution:** [#20119 — `contributions/2026-12-09_qudit_depolarizing_secret_sharing/NOTE.md`](../contributions/2026-12-09_qudit_depolarizing_secret_sharing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22200` | **Verifier SHA-256:** `b1926d478d9415a03b60a2e29a720e9c4e1823eabda8eca81adb9296c6aa92ea`
- **Verification:** **CLEAN PASS** — `python -W error verify_qudit_depolarizing_secret_sharing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuditDepolarizingSecretSharing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sequential depolarizing trajectory, modular Z_d outcome fraction 1/d, and linear secret reconstruction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mixStep_ge_min, mixStep_le_max, and mixStep_mono_invD (ALL_ZERO_BAD)
