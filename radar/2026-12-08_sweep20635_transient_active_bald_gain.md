# Sweep #20635 — Label-efficient active learning for early transient classification (`arXiv:2612.11320`, Cycle #2183)

- **Date:** 2026-12-08
- **Paper:** *Label-efficient active learning for early transient classification*, `arXiv:2612.11320` (`Active Learning & Astronomical Transients (astro-ph.IM)`)
- **Contribution:** [#18849 — `contributions/2026-12-08_transient_active_bald_gain/NOTE.md`](../contributions/2026-12-08_transient_active_bald_gain/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20665` | **Verifier SHA-256:** `7850e6c43d839936775604c75a3e8a7d833bddebbc5c57d3e1699a1cca625af6`
- **Verification:** **CLEAN PASS** — `python -W error verify_transient_active_bald_gain.py` -> `CHECKS=2`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransientActiveBaldGain.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 2 exact-Q diagonal Fisher batch acquisition traces and Tsallis BALD disagreement variance identities
- Formalized 20 Init-only Lean 4.36.0 theorems including fisherDen_ge_one, baldGap2_eq_jensen, and baldGap2_consensus (ALL_ZERO_BAD)
