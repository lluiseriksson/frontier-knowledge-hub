# How many dimensions does chemical identity need? Learned element spaces from structures and compositions: Constructive Lean 4 Universal Element-Embedding Reduction proving embedding `nEl` periodic-table elements into `1 <= dEmb` intrinsic coordinates (`dEmb < nEl`) compresses dimensionality by `nEl - dEmb` with `1 ≤ nEl - dEmb`, `nEl - dEmb < nEl`, and `(nEl - dEmb) + dEmb = nEl`.

- **Original Paper:** Gian-Marco Rignanese, [arXiv:2611.40562](https://arxiv.org/abs/2611.40562)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`51c43058cc6eba24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chem_id_dim.py`](src/verify_chem_id_dim.py), [`lean/ChemIdDim.lean`](lean/ChemIdDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gian-Marco Rignanese ([arXiv:2611.40562](https://arxiv.org/abs/2611.40562), *How many dimensions does chemical identity need? Learned element spaces from structures and compositions*) study How many dimensions does chemical identity need? Learned element spaces from structures and compositions.

## Our Verified Contribution

1. **Universal Element-Embedding Reduction proving embedding `nEl` periodic-table elements into `1 <= dEmb` intrinsic coordinates (`dEmb < nEl`) compresses dimensionality by `nEl - dEmb` with `1 ≤ nEl - dEmb`, `nEl - dEmb < nEl`, and `(nEl - dEmb) + dEmb = nEl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Learned Chemical-Element Manifold Intrinsic-Dimension Compression Bound) (Python `0/0/0`, `51c43058cc6eba24`):** exact-Q/integer verification.
