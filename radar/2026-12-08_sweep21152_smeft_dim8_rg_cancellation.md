# Sweep #21152 — Renormalization of the SMEFT to Dimension Eight: Fermionic Interactions III (`arXiv:2612.11160`, Cycle #2255)

- **Date:** 2026-12-08
- **Paper:** *Renormalization of the SMEFT to Dimension Eight: Fermionic Interactions III*, `arXiv:2612.11160` (`SMEFT Dimension-Eight Renormalization & RG Flow (hep-ph)`)
- **Contribution:** [#19191 — `contributions/2026-12-08_smeft_dim8_rg_cancellation/NOTE.md`](../contributions/2026-12-08_smeft_dim8_rg_cancellation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21182` | **Verifier SHA-256:** `9a7f2c915ec8cdc62a08b6f59cf76d7cd4b5dfd592fd8a727142a37bf989fcaa`
- **Verification:** **CLEAN PASS** — `python -W error verify_smeft_dim8_rg_cancellation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SmeftDim8RgCancellation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q SMEFT dim-8 Yukawa/hypercharge sectors confirming redundant shift cancellation and RG anomaly sign flips
- Formalized 20 Init-only Lean 4.36.0 theorems including onShellBeta_eq_closed, closedBeta_crit_vanish, and closedBeta_odd_g1 (ALL_ZERO_BAD)
