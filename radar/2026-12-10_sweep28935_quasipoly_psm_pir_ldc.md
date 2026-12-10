# Sweep #28935 — Quasipolynomial-size Private Simultaneous Messages, Improved PIR and LDC (`arXiv:2612.15483`, Cycle #3364)

- **Date:** 2026-12-10
- **Paper:** *Quasipolynomial-size Private Simultaneous Messages, Improved PIR and LDC*, `arXiv:2612.15483` (`Cryptography and Security (cs.CR); Computational Complexity (cs.CC); Information Theory (cs.IT)`)
- **Contribution:** [#25949 — `contributions/2026-12-10_quasipoly_psm_pir_ldc/NOTE.md`](../contributions/2026-12-10_quasipoly_psm_pir_ldc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28840` | **Verifier SHA-256:** `d2405f6a5ff7f68c42bdf7975d7282cff1ff79dc59adf9da7bad74e9b54707f4`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasipoly_psm_pir_ldc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasipolyPsmPirLdc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact cryptographic-complexity suites confirming F_2 additive garbling reconstruction, Fourier decoding, and 2^49 vs 2^85 exponent gap at n=128
- Formalized 20 Init-only Lean 4.36.0 theorems including additive_garbling_reconstruct, psm_128_quasipoly_lt_exp, and zero_correlation_balance (ALL_ZERO_BAD)
