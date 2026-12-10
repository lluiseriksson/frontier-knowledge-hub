# Sweep #25760 — A Mizohata--Takeuchi estimate for the cubic moment curve (`arXiv:2612.09672`, Cycle #2859)

- **Date:** 2026-12-10
- **Paper:** *A Mizohata--Takeuchi estimate for the cubic moment curve*, `arXiv:2612.09672` (`Harmonic Analysis & Restriction Theory, Mizohata-Takeuchi Estimate (math.CA)`)
- **Contribution:** [#23249 — `contributions/2026-12-10_mizohata_takeuchi_cubic_moment/NOTE.md`](../contributions/2026-12-10_mizohata_takeuchi_cubic_moment/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25665` | **Verifier SHA-256:** `ffa21021116abf454fd15014938fa6a466552f7b2d2e6c6b4612197232ad2c62`
- **Verification:** **CLEAN PASS** — `python -W error verify_mizohata_takeuchi.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MizohataTakeuchiCubic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Holder p=5, q=5/4 exponent cancellation, 19/90 improvement over CLPY 11/18, constant Wronskian det=12, and Vandermonde separation 6/125
- Formalized 20 Init-only Lean 4.36.0 theorems including cubic_wronskian_constant_12, vandermonde_factor_pos, and mt_exponent_beats_clpy (ALL_ZERO_BAD)
