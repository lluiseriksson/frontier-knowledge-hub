# Sweep #30342 — Thermal collapse and dynamical narrowing of a Th-229 nuclear clock transition in Calcium Fluoride (`arXiv:2612.15403`, Cycle #3436)

- **Date:** 2026-12-11
- **Paper:** *Thermal collapse and dynamical narrowing of a Th-229 nuclear clock transition in Calcium Fluoride*, `arXiv:2612.15403` (`Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#27191 — `contributions/2026-12-11_th229_nuclear_clock_narrowing/NOTE.md`](../contributions/2026-12-11_th229_nuclear_clock_narrowing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30247` | **Verifier SHA-256:** `347a5d6527d2e7f8239de0a5ee6b561020cc1028a541ab5237ca8f9d2d2a209c`
- **Verification:** **CLEAN PASS** — `python -W error verify_th229_nuclear_clock_narrowing.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Th229NuclearClockNarrowing.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Th-229:CaF2 spectroscopy suites confirming exact nuclear quadrupole zero-trace levels, C_3v EFG motional collapse, and 114-150 meV activation range
- Formalized 20 Init-only Lean 4.36.0 theorems including efg_laplace_trace_zero, efg_asymmetry_ratio_exact, and quadrupole_ground_trace_zero (ALL_ZERO_BAD)
