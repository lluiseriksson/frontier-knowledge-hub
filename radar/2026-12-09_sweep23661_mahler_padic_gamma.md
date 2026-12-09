# Sweep #23661 — Highly structured complex orientations are atypically p-typical (`arXiv:2612.10553`, Cycle #2540)

- **Date:** 2026-12-09
- **Paper:** *Highly structured complex orientations are atypically p-typical*, `arXiv:2612.10553` (`Chromatic Homotopy Theory, p-Typical Complex Orientations & Mahler Coefficients (math.AT)`)
- **Contribution:** [#21430 — `contributions/2026-12-09_mahler_padic_gamma/NOTE.md`](../contributions/2026-12-09_mahler_padic_gamma/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23566` | **Verifier SHA-256:** `5fb831d35a779727bd337987dc07c4060bbbbebc398aaad712d59a25ac9daf96`
- **Verification:** **CLEAN PASS** — `python -W error verify_mahler_padic_gamma.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MahlerPAdicGamma.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Mahler difference recurrence, Morita p-adic Gamma unit sign, and binomial dimension gap checks
- Formalized 20 Init-only Lean 4.36.0 theorems including fwd_diff_shift, fwd_diff_add, and morita_step_invol (ALL_ZERO_BAD)
