# Sweep #23662 — Commuting pairs and harada numbers of Finite nilpotent Groups (`arXiv:2612.10552`, Cycle #2541)

- **Date:** 2026-12-09
- **Paper:** *Commuting pairs and harada numbers of Finite nilpotent Groups*, `arXiv:2612.10552` (`Finite Group Theory, Commuting Pairs & Harada Numbers (math.GR)`)
- **Contribution:** [#21431 — `contributions/2026-12-09_nilpotent_commuting_harada/NOTE.md`](../contributions/2026-12-09_nilpotent_commuting_harada/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23567` | **Verifier SHA-256:** `80caf685f5561b05c33098f18e48bf46a4aa4a7d9160400808c42c03c22cbcc1`
- **Verification:** **CLEAN PASS** — `python -W error verify_nilpotent_commuting_harada.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NilpotentCommutingHarada.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q D_4/Q_8 Harada chains, commuting pair count |Omega|=40, and M(Z/6Z) <= k/N checks
- Formalized 20 Init-only Lean 4.36.0 theorems including commuting_count_monotone, harada_gap_nonneg, and marginal_pair_partition (ALL_ZERO_BAD)
