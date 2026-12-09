# Sweep #24202 — Spontaneous CP Violation in Split Supersymmetry (`arXiv:2612.10254`, Cycle #2636)

- **Date:** 2026-12-09
- **Paper:** *Spontaneous CP Violation in Split Supersymmetry*, `arXiv:2612.10254` (`High Energy Physics - Phenomenology & Theory (hep-ph, hep-th)`)
- **Contribution:** [#21871 — `contributions/2026-12-09_split_susy_no_scale_cp_potential/NOTE.md`](../contributions/2026-12-09_split_susy_no_scale_cp_potential/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24107` | **Verifier SHA-256:** `9c00fff0a8c7842f24d219ede89b32b27f1769c51ca48d2c9328cc51de5a6ce7`
- **Verification:** **CLEAN PASS** — `python -W error verify_split_susy_no_scale_cp_potential.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SplitSusyNoScaleCpPotential.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaussian-rational F-term vacuum flatness, saddle cross-term identity, and global quadratic lower bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including vacuum_flat_along_ft, cross_term_zero_at_fterm, and complete_square_identity (ALL_ZERO_BAD)
