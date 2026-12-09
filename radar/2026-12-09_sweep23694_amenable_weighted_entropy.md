# Sweep #23694 — Weighted Entropy and Pressure of Induced Amenable Group Actions (`arXiv:2612.10441`, Cycle #2573)

- **Date:** 2026-12-09
- **Paper:** *Weighted Entropy and Pressure of Induced Amenable Group Actions*, `arXiv:2612.10441` (`Dynamical Systems, Amenable Group Actions & Weighted Entropy Towers (math.DS)`)
- **Contribution:** [#21463 — `contributions/2026-12-09_amenable_weighted_entropy/NOTE.md`](../contributions/2026-12-09_amenable_weighted_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23599` | **Verifier SHA-256:** `221361235f6d0d445e9dc675de663fc3ca64e524f28556c6c751ec836bddff43`
- **Verification:** **CLEAN PASS** — `python -W error verify_amenable_weighted_entropy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AmenableWeightedEntropy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q factor-tower weighted entropy envelope, empirical barycenter unit mass, and zero-entropy collapse checks
- Formalized 20 Init-only Lean 4.36.0 theorems including weighted_entropy_nonneg, weighted_upper_monotone, and weighted_entropy_pos_first (ALL_ZERO_BAD)
