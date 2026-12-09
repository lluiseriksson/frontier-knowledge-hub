# Sweep #22622 — Finite-time blow-up for a dissipative p-biharmonic wave equation with logarithmic nonlinearity at arbitrary positive initial energy (`arXiv:2612.10850`, Cycle #2390)

- **Date:** 2026-12-09
- **Paper:** *Finite-time blow-up for a dissipative p-biharmonic wave equation with logarithmic nonlinearity at arbitrary positive initial energy*, `arXiv:2612.10850` (`Dissipative p-Biharmonic Wave Equation & Nehari Depth (math.AP)`)
- **Contribution:** [#20516 — `contributions/2026-12-09_pbiharmonic_nehari_depth/NOTE.md`](../contributions/2026-12-09_pbiharmonic_nehari_depth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22212` | **Verifier SHA-256:** `8d8730f50a27a55ee682e4c539f1414a6a009f8fe0a82ff260ad4e016286975b`
- **Verification:** **CLEAN PASS** — `python -W error verify_pbiharmonic_nehari_depth.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PbiharmonicNehariDepth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Nehari depth decomposition, arbitrary-positive-energy blow-up gap, and Sobolev exponent window checks
- Formalized 20 Init-only Lean 4.36.0 theorems including coerciveDepth_nonneg, nehariScaled_ge_coercive, and blowupInitGap_pos_of_lt (ALL_ZERO_BAD)
