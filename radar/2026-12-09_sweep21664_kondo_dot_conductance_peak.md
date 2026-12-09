# Sweep #21664 — Reflection phase of a Kondo quantum dot probed by Fabry-Pérot interferometry (`arXiv:2612.11011`, Cycle #2322)

- **Date:** 2026-12-09
- **Paper:** *Reflection phase of a Kondo quantum dot probed by Fabry-Pérot interferometry*, `arXiv:2612.11011` (`Kondo Quantum Dot Fabry-Perot Scattering (cond-mat.str-el)`)
- **Contribution:** [#19668 — `contributions/2026-12-09_kondo_dot_conductance_peak/NOTE.md`](../contributions/2026-12-09_kondo_dot_conductance_peak/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21694` | **Verifier SHA-256:** `c436bc23ed17d69829c9c08b10e0f5e1e78f9229c275b11241fca07ae280b2f7`
- **Verification:** **CLEAN PASS** — `python -W error verify_kondo_dot_conductance_peak.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KondoDotConductancePeak.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Fabry-Perot scattering matrices confirming unitarity and symmetric conductance resonance peak
- Formalized 20 Init-only Lean 4.36.0 theorems including asymGap_factored, unitDetNum_unitary, and landauer_le_one (ALL_ZERO_BAD)
