# Sweep #29840 — Proof or Hack? Hacks are Contagious, Intelligence is Less So (`arXiv:2612.15466`, Cycle #3379)

- **Date:** 2026-12-10
- **Paper:** *Proof or Hack? Hacks are Contagious, Intelligence is Less So*, `arXiv:2612.15466` (`Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`)
- **Contribution:** [#26749 — `contributions/2026-12-10_proof_or_hack_d2_transfer/NOTE.md`](../contributions/2026-12-10_proof_or_hack_d2_transfer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29745` | **Verifier SHA-256:** `6ed29434a2a10ff2c4200fc9a2e86060eb7ce60a7c6642b30783caa49f0e8662`
- **Verification:** **CLEAN PASS** — `python -W error verify_proof_or_hack_d2_transfer.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProofOrHackD2Transfer.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q verification-audit suites confirming 512x multi-task transfer separation, contradictory-pair consistency bounds, and swarm contagion expectations
- Formalized 20 Init-only Lean 4.36.0 theorems including sound_pair_consistency_cap, swarm_contagion_exceeds_clean, and diversity_tasks_amplify_separation (ALL_ZERO_BAD)
