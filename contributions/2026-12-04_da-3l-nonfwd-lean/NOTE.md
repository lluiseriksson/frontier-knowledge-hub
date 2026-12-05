# Three-Loop QCD Evolution for Nonforward Hadron Distribution Amplitudes: Constructive Lean 4 Universal Conformal-Anomalous Kernel Split proving three-loop ERBL evolution kernel magnitude `kTot` decomposed into up-to-2-loop conformal part `kTwo` and genuine non-conformal 3-loop shift `1 <= kThree` (`kTwo + kThree = kTot`) satisfies `kTwo < kTot` and `kTot - kTwo = kThree`.

- **Original Paper:** Long-Bin Chen, Yao Ji, Bo-Xuan Shi et al., [arXiv:2611.38840](https://arxiv.org/abs/2611.38840)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61a7253b68644300`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_da_3l_nonfwd.py`](src/verify_da_3l_nonfwd.py), [`lean/Da3lNonfwd.lean`](lean/Da3lNonfwd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Long-Bin Chen, Yao Ji, Bo-Xuan Shi et al. ([arXiv:2611.38840](https://arxiv.org/abs/2611.38840), *Three-Loop QCD Evolution for Nonforward Hadron Distribution Amplitudes*) study Three-Loop QCD Evolution for Nonforward Hadron Distribution Amplitudes.

## Our Verified Contribution

1. **Universal Conformal-Anomalous Kernel Split proving three-loop ERBL evolution kernel magnitude `kTot` decomposed into up-to-2-loop conformal part `kTwo` and genuine non-conformal 3-loop shift `1 <= kThree` (`kTwo + kThree = kTot`) satisfies `kTwo < kTot` and `kTot - kTwo = kThree`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nonforward Hadron Distribution-Amplitude Two-Loop-Plus-Three-Loop Evolution Kernel) (Python `0/0/0`, `61a7253b68644300`):** exact-Q/integer verification.
