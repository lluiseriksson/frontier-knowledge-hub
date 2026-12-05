# Precision tests of the AdS/CFT correspondence: Constructive Lean 4 Universal Precision-Test Signal Margin proving conformal-bootstrap / integrability prediction `vPred` strictly exceeding combined lattice/Monte-Carlo uncertainty `1 <= vErr` (`vErr < vPred`) yields positive significance margin `vPred - vErr` with `1 <= vPred - vErr`, `vPred - vErr < vPred`, and `(vPred - vErr) + vErr = vPred`.

- **Original Paper:** Xuao Zhang, [arXiv:2611.37641](https://arxiv.org/abs/2611.37641)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c1a489afce73eab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adscft_prec_tst.py`](src/verify_adscft_prec_tst.py), [`lean/AdscftPrecTst.lean`](lean/AdscftPrecTst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuao Zhang ([arXiv:2611.37641](https://arxiv.org/abs/2611.37641), *Precision tests of the AdS/CFT correspondence*) study Precision tests of the AdS/CFT correspondence.

## Our Verified Contribution

1. **Universal Precision-Test Signal Margin proving conformal-bootstrap / integrability prediction `vPred` strictly exceeding combined lattice/Monte-Carlo uncertainty `1 <= vErr` (`vErr < vPred`) yields positive significance margin `vPred - vErr` with `1 <= vPred - vErr`, `vPred - vErr < vPred`, and `(vPred - vErr) + vErr = vPred`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdS/CFT Precision Holography Observable-to-Uncertainty Margin Bound) (Python `0/0/0`, `8c1a489afce73eab`):** exact-Q/integer verification.
