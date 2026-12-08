# Sweep #19910 — Proof of a Conjecture of Tokushige on Cross-2-intersecting Families (`arXiv:2612.11128`, Cycle #1903)

- **Date:** 2026-12-08
- **Paper:** *Proof of a Conjecture of Tokushige on Cross-2-intersecting Families*, `arXiv:2612.11128` (`Extremal Set Theory & EKR Combinatorics (math.CO)`)
- **Contribution:** [#18414 — `contributions/2026-12-08_tokushige_cross_two_intersecting/NOTE.md`](../contributions/2026-12-08_tokushige_cross_two_intersecting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19940` | **Verifier SHA-256:** `dcd237b2304b82c59633f770508500c291fe38798e717fd03ff1ac30c1fac44f`
- **Verification:** **CLEAN PASS** — `python -W error verify_tokushige_cross_two_intersecting.py` -> `CHECKS=313`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TokushigeCrossTwoIntersecting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 313 exact binomial bounds, saturation of (4,4)->16 and (7,6,3,3)->20 dual star/AK families, and tightness of 3(k-1) improving Borg's 6(k-2)+ell-1
- Formalized 20 Init-only Lean 4.36.0 theorems proving 3(k-1) <= 6(k-2)+ell-1 for k>=3, ell>=2, equivalence to Bao-Ji (t+1)(k-t+1) at t=2, and EKR threshold monotonicity (ALL_ZERO_BAD)
