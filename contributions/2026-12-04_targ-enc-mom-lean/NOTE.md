# When is simple target encoding optimal? Moment exactness for sparse categorical features, and the limits of estimating their information: Constructive Lean 4 Universal One-Hot vs Target-Encoding Compression proving collapsing a `k`-level sparse categorical feature (`1 < k`) to 1 scalar target-encoded coordinate eliminates `k - 1` dummy columns with `1 ≤ k - 1`, `k - 1 < k`, and `(k - 1) + 1 = k`.

- **Original Paper:** Damián G. Hernández, [arXiv:2611.37578](https://arxiv.org/abs/2611.37578)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2a9e8f0c45a699b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_targ_enc_mom.py`](src/verify_targ_enc_mom.py), [`lean/TargEncMom.lean`](lean/TargEncMom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Damián G. Hernández ([arXiv:2611.37578](https://arxiv.org/abs/2611.37578), *When is simple target encoding optimal? Moment exactness for sparse categorical features, and the limits of estimating their information*) study When is simple target encoding optimal? Moment exactness for sparse categorical features, and the limits of estimating their information.

## Our Verified Contribution

1. **Universal One-Hot vs Target-Encoding Compression proving collapsing a `k`-level sparse categorical feature (`1 < k`) to 1 scalar target-encoded coordinate eliminates `k - 1` dummy columns with `1 ≤ k - 1`, `k - 1 < k`, and `(k - 1) + 1 = k`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse-Categorical Target-Encoding Cardinality-Collapse Savings Identity) (Python `0/0/0`, `d2a9e8f0c45a699b`):** exact-Q/integer verification.
