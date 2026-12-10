# A Mizohata--Takeuchi estimate for the cubic moment curve (`arXiv:2612.09672`)

- **Cycle:** `#2859` | **Contrib:** `#23249` | **Sweep:** `#25760`
- **Opportunity ID:** `OPP-2026-12-10-25665`
- **Domain:** `Harmonic Analysis & Restriction Theory, Mizohata-Takeuchi Estimate (math.CA)`
- **Python Verifier (`-W error`):** [`verify_mizohata_takeuchi.py`](./verify_mizohata_takeuchi.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ffa21021116abf454fd15014938fa6a466552f7b2d2e6c6b4612197232ad2c62`
- **Lean 4.36.0 Module:** [`MizohataTakeuchiCubic.lean`](./MizohataTakeuchiCubic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact R^{2/5} Mizohata-Takeuchi Holder assembly canceling M and |S| (19/90 gain over CLPY R^{11/18} and below surface R^{1/2}) plus constant cubic moment Wronskian det=12.

- Verified 3 exact-Q suites covering Holder p=5, q=5/4 exponent cancellation, 19/90 improvement over CLPY 11/18, constant Wronskian det=12, and Vandermonde separation 6/125
- Formalized 20 Init-only Lean 4.36.0 theorems including cubic_wronskian_constant_12, vandermonde_factor_pos, and mt_exponent_beats_clpy (ALL_ZERO_BAD)
