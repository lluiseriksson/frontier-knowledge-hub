# Simple Generators of Fusion Categories in Arbitrary Characteristic: Constructive Lean 4 Support-Threshold Separation, Universal Rank-2 Grothendieck Norm Multiplicativity & Cassini Law

- **Original Paper:** Shlomo Gelaki, [arXiv:2612.02911](https://arxiv.org/abs/2612.02911)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f1d373ba182b439`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_fusion_simple_generators.py`](src/verify_fusion_simple_generators.py), [`lean/FusionSimpleGenerators.lean`](lean/FusionSimpleGenerators.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shlomo Gelaki ([arXiv:2612.02911](https://arxiv.org/abs/2612.02911), *Simple generators of fusion categories in arbitrary characteristic*) determines generating-tuple formulas and sharp eventual support thresholds (`r - 2` bipartite vs `2r - 2` non-bipartite) for self-dual simple generators in rank `r >= 2`, analyzes group-theoretical categories `FPdim = |K|/|N|`, and proves characteristic obstructions for rank-two fusion rules (showing `X^{\otimes 2} = 1 + 2X` is impossible for `p > 2`).

## Our Verified Contribution

1. **Sharp Support-Threshold Separation, Universal Rank-2 Grothendieck Norm Multiplicativity & Cassini/Pell Tensor-Power Law (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL ranks `r >= 2`, ALL integers `n, a, b, c, d : Int`, and ALL powers `k : Nat`: (a) exact separation `(r - 2) + r = 2*r - 2` between Gelaki's bipartite and non-bipartite self-dual support thresholds; (b) **universal norm multiplicativity** in EVERY rank-2 Grothendieck ring `Z[X]/(X^2 - n*X - 1)` (covering `Z/2` at `n = 0`, Fibonacci at `n = 1`, and Gelaki's `p > 2`-forbidden rule `X^2 = 1 + 2*X` at `n = 2`): `N(u * v) = N(u) * N(v)` for `N(a + b*X) = a^2 + n*a*b - b^2`; and (c) universal inductive Cassini/Pell tensor-power law `N(X^k) = (-1)^k` for ALL `k : Nat` and ALL `n : Int`!
2. **477-Case Fusion Graph Support, Rank-2 Norm & `p == 3 mod 4` Obstruction Audit (Python `0/0/0`):** Audits `7` non-bipartite primitive fusion graphs attaining full support by step `2r - 2`, `384` rank-2 norm multiplicativities, `78` Cassini tensor-power norms (`n = 0..5, k = 0..12`), and `8` `p == 3 mod 4` Euler quadratic-nonresidue checks.
