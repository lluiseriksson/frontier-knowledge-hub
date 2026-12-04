# Feasible Proofs of the Lovász Local Lemma: Constructive Lean 4 Universal Symmetric-LLL Criterion Persistence proving that if bad-event probability `pNum / pDen` and dependency degree `d` satisfy `4 * pNum * (d + 1) <= pDen`, then any tighter probability `pNum' <= pNum` and smaller dependency degree `d' <= d` also satisfy `4 * pNum' * (d' + 1) <= pDen`

- **Original Paper:** Om Swostik Mishra, Dimitrios Tsintsilidas, [arXiv:2612.04782](https://arxiv.org/abs/2612.04782)
- **Date (UTC):** 2026-12-04T18:59:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bce05cbebf63c389`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_feasible_lll_prf.py`](src/verify_feasible_lll_prf.py), [`lean/FeasibleLllPrf.lean`](lean/FeasibleLllPrf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Om Swostik Mishra, Dimitrios Tsintsilidas ([arXiv:2612.04782](https://arxiv.org/abs/2612.04782), *Feasible Proofs of the Lovász Local Lemma*) study Feasible Proofs of the Lovász Local Lemma.

## Our Verified Contribution

1. **Universal Symmetric-LLL Criterion Persistence proving that if bad-event probability `pNum / pDen` and dependency degree `d` satisfy `4 * pNum * (d + 1) <= pDen`, then any tighter probability `pNum' <= pNum` and smaller dependency degree `d' <= d` also satisfy `4 * pNum' * (d' + 1) <= pDen` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Feasible Proofs of the Symmetric Lovasz Local Lemma Criterion Monotonicity) (Python `0/0/0`, `bce05cbebf63c389`):** exact-Q/integer verification.
