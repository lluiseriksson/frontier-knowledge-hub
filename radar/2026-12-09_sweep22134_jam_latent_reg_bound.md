# Sweep #22134 — JAM: A Joint-Embedding Predictive Action Model for Visual Robot Control (`arXiv:2612.10944`, Cycle #2347)

- **Date:** 2026-12-09
- **Paper:** *JAM: A Joint-Embedding Predictive Action Model for Visual Robot Control*, `arXiv:2612.10944` (`Joint-Embedding Predictive Action Models for Visual Control (cs.RO)`)
- **Contribution:** [#20083 — `contributions/2026-12-09_jam_latent_reg_bound/NOTE.md`](../contributions/2026-12-09_jam_latent_reg_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22164` | **Verifier SHA-256:** `fd9c31b9d50f72d2b788951c25379363d79079582397cc1e2f32878027c59ab8`
- **Verification:** **CLEAN PASS** — `python -W error verify_jam_latent_reg_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JamLatentRegBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q JAM latent regularization and joint-objective bounds confirming collapse-avoidance zero characterization
- Formalized 20 Init-only Lean 4.36.0 theorems including isoReg_zero_iff, isoReg_sig_symm, and jamObj_mono_shape (ALL_ZERO_BAD)
