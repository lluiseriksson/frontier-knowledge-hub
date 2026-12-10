# Sweep #27822 — Coset-Based Construction of Zappa-Szep Product and Mealy Automata (`arXiv:2612.08942`, Cycle #3141)

- **Date:** 2026-12-10
- **Paper:** *Coset-Based Construction of Zappa-Szep Product and Mealy Automata*, `arXiv:2612.08942` (`Group Theory (math.GR)`)
- **Contribution:** [#25031 — `contributions/2026-12-10_zappa_szep_cosets/NOTE.md`](../contributions/2026-12-10_zappa_szep_cosets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27727` | **Verifier SHA-256:** `9b1f9e511f1f0857c664d7978d1428877eaf44449a5ffa4467477df494c0d8ac`
- **Verification:** **CLEAN PASS** — `python -W error verify_zappa_szep_cosets.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZappaSzepCosets.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact permutation-group suites confirming unique 24-element coset factorization S_4 = S_3 * C_4, non-trivial left/right actions, and associative multiplication
- Formalized 20 Init-only Lean 4.36.0 theorems including zappa_szep_left_assoc_id, s3_c4_s4_order, and coset_action_orbit_size (ALL_ZERO_BAD)
