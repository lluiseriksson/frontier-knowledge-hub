# Information-Geometry Qubit Complexity: Constructive Lean 4 Scale, [0,1]-Range, Time-Reversal & Rational SO(3) Cayley Basis Invariance

- **Original Paper:** Carlo Cafaro & James Schneeloch, [arXiv:2612.02111](https://arxiv.org/abs/2612.02111)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3f5a0cb296e5ca9`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_qubit_complexity_invariance.py`](src/verify_qubit_complexity_invariance.py), [`lean/QubitComplexityInvariance.lean`](lean/QubitComplexityInvariance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlo Cafaro and James Schneeloch ([arXiv:2612.02111](https://arxiv.org/abs/2612.02111)) study information-geometric complexity `C = (V_max - V_bar) / V_max` of single-qubit Bloch-sphere trajectories.

## Our Verified Contribution

1. **Exact Scale, `[0, 1]`-Range, Arbitrary-Length Time-Reversal & Universal Rational `SO(3)` Cayley Basis Invariance (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) positive scale invariance and exact `[0, 1]` bounds with extremal characterizations; (b) exact time-reversal invariance of BOTH `listSum vs.reverse = listSum vs` and `listMaxAcc m vs.reverse = listMaxAcc m vs` for EVERY finite trajectory `vs : List Int`; and (c) universal rational Cayley `SO(3)` norm invariance `|M(a,b,c) v|^2 = (1+a^2+b^2+c^2)^2 |v|^2` for all `(a,b,c,x,y,z) ∈ ℤ^6` via Lagrange's 3D cross-product identity!
2. **645-Check Complexity & Rational `SO(3)` Basis Audit (Python `0/0/0`):** Audits 20 scale/time-reversal/range checks and 625 exact rational `SO(3)` Bloch-basis rotations.
