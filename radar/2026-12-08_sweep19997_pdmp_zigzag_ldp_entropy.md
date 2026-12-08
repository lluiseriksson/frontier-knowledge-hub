# Sweep #19997 — On empirical-measure large deviations for piecewise deterministic Markov processes (`arXiv:2612.11541`, Cycle #1990)

- **Date:** 2026-12-08
- **Paper:** *On empirical-measure large deviations for piecewise deterministic Markov processes*, `arXiv:2612.11541` (`Probability Theory & Piecewise Deterministic Markov Processes (math.PR)`)
- **Contribution:** [#18501 — `contributions/2026-12-08_pdmp_zigzag_ldp_entropy/NOTE.md`](../contributions/2026-12-08_pdmp_zigzag_ldp_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20027` | **Verifier SHA-256:** `79039a9cc06d78a759938e264ce6ffa3ecb9fca085f4c855d5065f4982aaf35a`
- **Verification:** **CLEAN PASS** — `python -W error verify_pdmp_zigzag_ldp_entropy.py` -> `CHECKS=21`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PdmpZigzagLdpEntropy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 21 exact-Q Poisson relative entropy Taylor/Legendre lower bounds and zig-zag Fokker-Planck flux symmetry rho' = -(phi+ - phi-) rho
- Formalized 20 Init-only Lean 4.36.0 theorems including legendreRateObj_linear_lower, velAsymmetry_balanced, and zigzag_positive_density_balance (ALL_ZERO_BAD)
