# Proof of a Conjecture of Tokushige on Cross-2-intersecting Families (`arXiv:2612.11128`)

- **Cycle:** `#1903` | **Contrib:** `#18414` | **Sweep:** `#19910`
- **Opportunity ID:** `OPP-2026-12-08-19940`
- **Domain:** `Extremal Set Theory & EKR Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_tokushige_cross_two_intersecting.py`](./verify_tokushige_cross_two_intersecting.py) — `CHECKS=313`, `OVERALL: ALL PASS`, `CERT_SHA256=dcd237b2304b82c59633f770508500c291fe38798e717fd03ff1ac30c1fac44f`
- **Lean 4.36.0 Module:** [`lean/TokushigeCrossTwoIntersecting.lean`](./lean/TokushigeCrossTwoIntersecting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Tokushige's conjecture: for 2 <= ell <= k and min(m,n) >= 3(k-1), cross-2-intersecting families A subset [n]^k, B subset [m]^ell obey |A||B| <= C(n-2,k-2) C(m-2,ell-2) with full equality characterization.

- Verified 313 exact binomial bounds, saturation of (4,4)->16 and (7,6,3,3)->20 dual star/AK families, and tightness of 3(k-1) improving Borg's 6(k-2)+ell-1
- Formalized 20 Init-only Lean 4.36.0 theorems proving 3(k-1) <= 6(k-2)+ell-1 for k>=3, ell>=2, equivalence to Bao-Ji (t+1)(k-t+1) at t=2, and EKR threshold monotonicity (ALL_ZERO_BAD)
