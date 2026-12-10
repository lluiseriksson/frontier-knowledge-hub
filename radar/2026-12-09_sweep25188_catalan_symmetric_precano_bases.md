# Sweep #25188 — Dual Pre-canonical bases and Catalan symmetric functions (`arXiv:2612.10005`, Cycle #2732)

- **Date:** 2026-12-09
- **Paper:** *Dual Pre-canonical bases and Catalan symmetric functions*, `arXiv:2612.10005` (`Combinatorics & Representation Theory, Catalan Symmetric Functions (math.CO, math.RT)`)
- **Contribution:** [#22752 — `contributions/2026-12-09_catalan_symmetric_precano_bases/NOTE.md`](../contributions/2026-12-09_catalan_symmetric_precano_bases/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25093` | **Verifier SHA-256:** `981fdf6b1328ffcbf7d4a7daa2de13b97945229563adc6740a27a83697e2a8c9`
- **Verification:** **CLEAN PASS** — `python -W error verify_catalan_precano_bases.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CatalanSymmetricPreCanoBases.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Z/Q suites over additive root heights [3,2,5], upper-order ideal closure (n=5), alternating binomial IE, and Catalan recurrence C_6=132
- Formalized 20 Init-only Lean 4.36.0 theorems including dom3_antisymm, height3_nonneg_of_dom, and upperIdeal_closure (ALL_ZERO_BAD)
