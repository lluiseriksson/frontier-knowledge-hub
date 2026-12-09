# Sweep #21675 — Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays (`arXiv:2612.10985`, Cycle #2333)

- **Date:** 2026-12-09
- **Paper:** *Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays*, `arXiv:2612.10985` (`Josephson Ring Arrays & Harmonic Periodicity (cond-mat.supr-con)`)
- **Contribution:** [#19679 — `contributions/2026-12-09_ring_josephson_neff_mean/NOTE.md`](../contributions/2026-12-09_ring_josephson_neff_mean/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21705` | **Verifier SHA-256:** `a875fbc5fd9fef7e25ab6f55c32e61a651eddd045fbb8da365bdb346340e221f`
- **Verification:** **CLEAN PASS** — `python -W error verify_ring_josephson_neff_mean.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RingJosephsonNeffMean.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q ring Josephson array periods confirming generalized harmonic mean squeezing and Kirchhoff sum bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including neff_between_squares, neff_harm_le_geom, and squidCur_le_two_ic (ALL_ZERO_BAD)
