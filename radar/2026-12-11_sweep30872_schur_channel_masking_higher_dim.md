# Sweep #30872 — Masking of quantum channels in arbitrary dimension (`arXiv:2612.17255`, Cycle #3521)

- **Date:** 2026-12-11
- **Paper:** *Masking of quantum channels in arbitrary dimension*, `arXiv:2612.17255` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27636 — `contributions/2026-12-11_schur_channel_masking_higher_dim/NOTE.md`](../contributions/2026-12-11_schur_channel_masking_higher_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30332` | **Verifier SHA-256:** `fc6df232de16b519c2f264e2f2839afb0c82bd7fc747ead195d763e3270044eb`
- **Verification:** **CLEAN PASS** — `python -W error verify_schur_channel_masking_higher_dim.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SchurChannelMaskingHigherDim.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q quantum-channel suites confirming U1/U2 noncommuting qutrit counterexample & off-diagonal swap |2><3| -> (-|2><3|+|3><2|)/2 and Schur traces
- Formalized 20 Init-only Lean 4.36.0 theorems including ssa_sandwich_equality, cond_mutual_info_chain, and counterexample_dimension_three (ALL_ZERO_BAD)
