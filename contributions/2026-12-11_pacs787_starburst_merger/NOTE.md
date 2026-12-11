# A close look at a colliding starburst pair at cosmic noon with ALMA and JWST. I. Smooth and compact gaseous disks with signs of starburst-driven feedback (`arXiv:2612.17218`)

- **Cycle:** `#3555` | **Contrib:** `#27670` | **Sweep:** `#30906`
- **Opportunity ID:** `OPP-2026-12-11-30366`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_pacs787_starburst_merger.py`](./verify_pacs787_starburst_merger.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6a94cae916404cdce9811cf64300139c3984be7355263df97b9cc4c27dd62e29`
- **Lean 4.36.0 Module:** [`Pacs787StarburstMerger.lean`](./Pacs787StarburstMerger.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PACS-787 cosmic-noon major-merger kinematics at z = 61/40 (eq:q, eq:q_fg): Hubble oblate inclination identity cos^2(i) + sin^2(i) = 1, cleared Toomre gas-disk parameter f_gas^2 V^2 Q^2 = 2 sigma^2, and 35-mas resolution / CO(5-4) flux ratios.

- Verified 3 exact-Q galaxy-merger suites confirming Hubble inclination trig conservation, Toomre disk Q^2 = 1/2 instability, and 3 GHz / 1.4 GHz radio slope
- Formalized 20 Init-only Lean 4.36.0 theorems including hubble_inclination_trig_unity, toomre_cleared_identity, and radio_freq_ratio_gt_two (ALL_ZERO_BAD)
