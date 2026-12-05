# The Cost of Balance in Order-Sampled Model Comparisons: Constructive Lean 4 Universal Order-Balance Imbalance Identity proving forward `(A, B)` and reverse `(B, A)` comparison counts `(nAB, nBA)` obey `min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA`, achieving exact order balance iff `nAB = nBA`.

- **Original Paper:** Ricardo Fitas, [arXiv:2612.04425](https://arxiv.org/abs/2612.04425)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`16d123e190282903`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ord_samp_bal.py`](src/verify_ord_samp_bal.py), [`lean/OrdSampBal.lean`](lean/OrdSampBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ricardo Fitas ([arXiv:2612.04425](https://arxiv.org/abs/2612.04425), *The Cost of Balance in Order-Sampled Model Comparisons*) study The Cost of Balance in Order-Sampled Model Comparisons.

## Our Verified Contribution

1. **Universal Order-Balance Imbalance Identity proving forward `(A, B)` and reverse `(B, A)` comparison counts `(nAB, nBA)` obey `min nAB nBA + Int.natAbs ((nAB : Int) - (nBA : Int)) = max nAB nBA`, achieving exact order balance iff `nAB = nBA`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Order-Sampled Model Comparison Forward-Reverse Position Balance Identity) (Python `0/0/0`, `16d123e190282903`):** exact-Q/integer verification.
