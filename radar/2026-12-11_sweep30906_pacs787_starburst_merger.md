# Sweep #30906 — A close look at a colliding starburst pair at cosmic noon with ALMA and JWST. I. Smooth and compact gaseous disks with signs of starburst-driven feedback (`arXiv:2612.17218`, Cycle #3555)

- **Date:** 2026-12-11
- **Paper:** *A close look at a colliding starburst pair at cosmic noon with ALMA and JWST. I. Smooth and compact gaseous disks with signs of starburst-driven feedback*, `arXiv:2612.17218` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27670 — `contributions/2026-12-11_pacs787_starburst_merger/NOTE.md`](../contributions/2026-12-11_pacs787_starburst_merger/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30366` | **Verifier SHA-256:** `6a94cae916404cdce9811cf64300139c3984be7355263df97b9cc4c27dd62e29`
- **Verification:** **CLEAN PASS** — `python -W error verify_pacs787_starburst_merger.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Pacs787StarburstMerger.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q galaxy-merger suites confirming Hubble inclination trig conservation, Toomre disk Q^2 = 1/2 instability, and 3 GHz / 1.4 GHz radio slope
- Formalized 20 Init-only Lean 4.36.0 theorems including hubble_inclination_trig_unity, toomre_cleared_identity, and radio_freq_ratio_gt_two (ALL_ZERO_BAD)
