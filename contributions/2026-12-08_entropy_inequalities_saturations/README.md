# Research Pack: arXiv:2612.11014 (`EntropyInequalitiesSaturations`)

- **Paper:** `arXiv:2612.11014` (`quant-ph`)
- **Title:** Entropy Inequalities and Saturations
- **Authors:** Lin Zhang, Mengxin Lai
- **Sweep / Cycle:** `SW=19929` / `Cycle #1922` / `OPP-2026-12-08-19959`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural inequalities underlying Zhang and Lai's entropy continuity and saturation bounds: the sharp modulus symmetry $c = \min(|a - b|, 1 - |a - b|) \le \frac{1}{2}$, subadditivity $S(AB) \le S(A) + S(B)$ paired with Araki-Lieb triangle inequality $|S(A) - S(B)| \le S(AB)$, the exact convex Kullback-Leibler non-negativity kernel $x \ln(x/y) - (x - y) \ge 0$ verified via exact rational log brackets (`Taylor series` / Cauchy-Schwarz Pearson $\chi^2$ and $\ell^1$ Pinsker certificates), and exact monotonicity/bound relations for the sharp Lambert-$W$ / power prefactor $(1 - 1/v)^v$ in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_entropy_inequalities_saturations.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/EntropyInequalitiesSaturations.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.
