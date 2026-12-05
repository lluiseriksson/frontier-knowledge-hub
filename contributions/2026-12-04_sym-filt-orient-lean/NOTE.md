# High-Throughput Orientation Extraction via Symmetry-Adapted Filters: Constructive Lean 4 Universal Symmetry-Sector Pruning proving rotational fundamental domain `1 <= aFund` strictly smaller than full circle `aFull` (`aFund < aFull`) eliminates `aFull - aFund` symmetry-equivalent angles with `1 ≤ aFull - aFund`, `aFull - aFund < aFull`, and `(aFull - aFund) + aFund = aFull`.

- **Original Paper:** Caden Myers, Yucong Chen, Nathan Chalus et al., [arXiv:2611.34541](https://arxiv.org/abs/2611.34541)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cf6cb4a5fe2a24a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sym_filt_orient.py`](src/verify_sym_filt_orient.py), [`lean/SymFiltOrient.lean`](lean/SymFiltOrient.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Caden Myers, Yucong Chen, Nathan Chalus et al. ([arXiv:2611.34541](https://arxiv.org/abs/2611.34541), *High-Throughput Orientation Extraction via Symmetry-Adapted Filters*) study High-Throughput Orientation Extraction via Symmetry-Adapted Filters.

## Our Verified Contribution

1. **Universal Symmetry-Sector Pruning proving rotational fundamental domain `1 <= aFund` strictly smaller than full circle `aFull` (`aFund < aFull`) eliminates `aFull - aFund` symmetry-equivalent angles with `1 ≤ aFull - aFund`, `aFull - aFund < aFull`, and `(aFull - aFund) + aFund = aFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Symmetry-Adapted Filter Crystal-Orientation Fundamental-Sector Compression) (Python `0/0/0`, `2cf6cb4a5fe2a24a`):** exact-Q/integer verification.
