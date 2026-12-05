# Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction: Constructive Lean 4 Universal Monomer-Tetramer Site Packing proving a 3D lattice of `tot` sites packed with `1 <= nTet` disjoint 4-site discotic tetramers and `nMon` monomers (`4 * nTet + nMon = tot`) satisfies `nMon < tot` and `tot - nMon = 4 * nTet`.

- **Original Paper:** Qidong He, [arXiv:2611.34796](https://arxiv.org/abs/2611.34796)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf735506bfa54d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hl_mon_tet_3d.py`](src/verify_hl_mon_tet_3d.py), [`lean/HlMonTet3d.lean`](lean/HlMonTet3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qidong He ([arXiv:2611.34796](https://arxiv.org/abs/2611.34796), *Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction*) study Discotic columnar phase in a three-dimensional monomer-tetramer model of Heilmann and Lieb with side-to-side attraction.

## Our Verified Contribution

1. **Universal Monomer-Tetramer Site Packing proving a 3D lattice of `tot` sites packed with `1 <= nTet` disjoint 4-site discotic tetramers and `nMon` monomers (`4 * nTet + nMon = tot`) satisfies `nMon < tot` and `tot - nMon = 4 * nTet`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Heilmann-Lieb Monomer-Tetramer Lattice-Site Hard-Core Packing Conservation) (Python `0/0/0`, `dcf735506bfa54d0`):** exact-Q/integer verification.
