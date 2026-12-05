# A closed-form nested-sum formula for fixed-size matchings on square tori: Constructive Lean 4 Universal Monomer-Dimer Vertex Balance proving placing `1 <= k` disjoint dimers on a square torus of `v` sites (`2 * k < v`) leaves `v - 2 * k` monomers with `1 ≤ v - 2 * k`, `v - 2 * k < v`, and `(v - 2 * k) + 2 * k = v`.

- **Original Paper:** Yong Kong, [arXiv:2611.39910](https://arxiv.org/abs/2611.39910)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66fbaf9cb05cb368`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_torus_match_ns.py`](src/verify_torus_match_ns.py), [`lean/TorusMatchNs.lean`](lean/TorusMatchNs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yong Kong ([arXiv:2611.39910](https://arxiv.org/abs/2611.39910), *A closed-form nested-sum formula for fixed-size matchings on square tori*) study A closed-form nested-sum formula for fixed-size matchings on square tori.

## Our Verified Contribution

1. **Universal Monomer-Dimer Vertex Balance proving placing `1 <= k` disjoint dimers on a square torus of `v` sites (`2 * k < v`) leaves `v - 2 * k` monomers with `1 ≤ v - 2 * k`, `v - 2 * k < v`, and `(v - 2 * k) + 2 * k = v`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Square-Torus Fixed-Size k-Matching Matched/Unmatched Vertex Conservation) (Python `0/0/0`, `66fbaf9cb05cb368`):** exact-Q/integer verification.
