# From invariant subspaces to universal approximation in optimization: Constructive Lean 4 Universal Subspace-Approximation Improvement proving enriched invariant-subspace error `eNew < eOld` guarantees strictly positive approximation drop `1 <= eOld - eNew` with exact recovery `eNew + (eOld - eNew) = eOld`

- **Original Paper:** Krzysztof Leśniewski, [arXiv:2612.05491](https://arxiv.org/abs/2612.05491)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7ac2c62bb09940d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inv_subsp_uap.py`](src/verify_inv_subsp_uap.py), [`lean/InvSubspUap.lean`](lean/InvSubspUap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Krzysztof Leśniewski ([arXiv:2612.05491](https://arxiv.org/abs/2612.05491), *From invariant subspaces to universal approximation in optimization*) study From invariant subspaces to universal approximation in optimization.

## Our Verified Contribution

1. **Universal Subspace-Approximation Improvement proving enriched invariant-subspace error `eNew < eOld` guarantees strictly positive approximation drop `1 <= eOld - eNew` with exact recovery `eNew + (eOld - eNew) = eOld` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Invariant-Subspace Universal-Approximation Error-Reduction Law) (Python `0/0/0`, `c7ac2c62bb09940d`):** exact-Q/integer verification.
