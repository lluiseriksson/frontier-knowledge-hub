# Two-Part Odd-Multiplicity Partitions: Constructive Lean 4 Exact chi_8 = (-2/.) Character Equivalence, Symmetric-Square Decomposition & Period-4 Sign Flip

- **Original Paper:** Kilian Rausch & Johann Stumpenhusen, [arXiv:2612.02696](https://arxiv.org/abs/2612.02696)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42065276ac07232b`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_two_part_odd_partitions.py`](src/verify_two_part_odd_partitions.py), [`lean/TwoPartOddPartitions.lean`](lean/TwoPartOddPartitions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kilian Rausch and Johann Stumpenhusen ([arXiv:2612.02696](https://arxiv.org/abs/2612.02696), *On two part partitions*) study the weighted count `s(n)` of partitions `n = (2r_1 + 1)x + (2r_2 + 1)y` (`1 <= x < y`) weighted by `(-1)^{floor(r_1/2) + floor(r_2/2)}`, proving an explicit formula, lower bound, and eta-quotient / lacunary `q`-series decomposition.

## Our Verified Contribution

1. **Exact `chi_8` Dirichlet-Character Equivalence, Universal Symmetric-Square Identity & Period-4 Law (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL `r : Nat` and ALL finite sequences `xs : List Int`: (a) **exact Kronecker character identity**: `(-1)^{floor(r/2)} = chi_8(2*r + 1) = (-2 / (2*r + 1))` (`+1` iff `2r + 1 mod 8 in {1, 3}`, `-1` iff `{5, 7}`); (b) exact symmetric-square generating-function identity `2 * sum_{i < j} x_i x_j + sum_i x_i^2 = (sum_i x_i)^2` certifying `2 * S(q) = F(q)^2 - G(q)` at every truncation; and (c) exact period-4 periodicity `w(r + 4) = w(r)` and half-period sign flip `w(r + 2) = -w(r)`.
2. **Exact `q^{60}` Two-Part Partition, Symmetric-Square & Lacunary Theta-Product Audit (Python `0/0/0`):** Directly enumerates `s(1..60)`, verifies `2*S(q) == F(q)^2 - G(q)` through `q^{60}`, confirms `1 + 2*F(q) == (sum q^{u^2})*(sum q^{2v^2})` (`Z[sqrt(-2)]` norm representation count!) through `q^{60}`, and checks `101` `chi_8` values.
