# Sweep #19940 — Dynamics of Holomorphic Correspondences with Holes (`arXiv:2612.10956`, Cycle #1933)

- **Date:** 2026-12-08
- **Paper:** *Dynamics of Holomorphic Correspondences with Holes*, `arXiv:2612.10956` (`Complex Dynamics & Holomorphic Correspondences (math.DS)`)
- **Contribution:** [#18444 — `contributions/2026-12-08_holomorphic_correspondence_escape_rates/NOTE.md`](../contributions/2026-12-08_holomorphic_correspondence_escape_rates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19970` | **Verifier SHA-256:** `29aab85b819b2fea6ed32f7b2095e341e05c6e46e342d0abcec2766b7ece8072`
- **Verification:** **CLEAN PASS** — `python -W error verify_holomorphic_correspondence_escape_rates.py` -> `CHECKS=45`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HolomorphicCorrespondenceEscapeRates.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 45 exact-Q set-dynamics survivor chains, union-vs-inductive equivalence, and exact dyadic log-annulus partitions on J_{G_{(2,2)}}
- Formalized 20 Init-only Lean 4.36.0 theorems for dyadic_annulus_additivity, survivorInit_anti_mono, and escape power inequalities (ALL_ZERO_BAD)
