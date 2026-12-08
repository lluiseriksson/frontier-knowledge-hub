# Sweep #20674 — Kovacs memory in generalized Langevin dynamics: Signatures and timescales (`arXiv:2612.11231`, Cycle #2222)

- **Date:** 2026-12-08
- **Paper:** *Kovacs memory in generalized Langevin dynamics: Signatures and timescales*, `arXiv:2612.11231` (`Generalized Langevin Kovacs Memory Dynamics (cond-mat.soft, cond-mat.stat-mech)`)
- **Contribution:** [#18888 — `contributions/2026-12-08_kovacs_gle_force_piecewise/NOTE.md`](../contributions/2026-12-08_kovacs_gle_force_piecewise/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20704` | **Verifier SHA-256:** `5e826b84d021c20b9574d6839a4703ec1ed96f39bf33ee5a5f4f4f96f7bf58a5`
- **Verification:** **CLEAN PASS** — `python -W error verify_kovacs_gle_force_piecewise.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KovacsGleForcePiecewise.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Kovacs protocol and memory kernel frequencies confirming 0 < chi(s) <= 1/k
- Formalized 20 Init-only Lean 4.36.0 theorems including chiDen_ge_k, chiDen_mono_mem, and kovacsImpulse_balanced (ALL_ZERO_BAD)
