# Sweep #30937 — Security evaluation framework for integrated photonic components in quantum key distribution (`arXiv:2612.17145`, Cycle #3586)

- **Date:** 2026-12-11
- **Paper:** *Security evaluation framework for integrated photonic components in quantum key distribution*, `arXiv:2612.17145` (`Quantum Physics (quant-ph)`)
- **Contribution:** [#27701 — `contributions/2026-12-11_integrated_photonic_qkd_security/NOTE.md`](../contributions/2026-12-11_integrated_photonic_qkd_security/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30397` | **Verifier SHA-256:** `5e64a44c3f2bf2ad64dc03946a7b30bbbc780bee992c255798d5f1c11b54a54a`
- **Verification:** **CLEAN PASS** — `python -W error verify_integrated_photonic_qkd_security.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntegratedPhotonicQkdSecurity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q QKD-security suites confirming E_X algebraic simplification, balanced MMI error 3/8, and Devetak-Winter key-rate degradation
- Formalized 20 Init-only Lean 4.36.0 theorems including splitting_denom_factor_identity, ex_denominator_simplification, and attack_prob_strictly_reduces_key_rate (ALL_ZERO_BAD)
