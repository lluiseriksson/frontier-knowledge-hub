# Sweep #20057 — AI Safety: How Would We Know? Optimization, Evidence, and Assurance (`arXiv:2612.11547`, Cycle #2050)

- **Date:** 2026-12-08
- **Paper:** *AI Safety: How Would We Know? Optimization, Evidence, and Assurance*, `arXiv:2612.11547` (`AI Safety Assurance & Bradley-Terry Models (cs.AI)`)
- **Contribution:** [#18561 — `contributions/2026-12-08_bradley_terry_preference_evidence_bounds/NOTE.md`](../contributions/2026-12-08_bradley_terry_preference_evidence_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20087` | **Verifier SHA-256:** `31fc92e298deb427e05d95b17b81fccce667fe936d832fa4fc257c959efc77dc`
- **Verification:** **CLEAN PASS** — `python -W error verify_bradley_terry_preference_evidence_bounds.py` -> `CHECKS=44`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BradleyTerryPreferenceEvidenceBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 44 exact-Q assurance amplification bounds, Bradley-Terry tie symmetries, and stochastic transitivity guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including bt_winner_ge_half, failSurv_strict_lt_den, and amplification_monotone_step (ALL_ZERO_BAD)
