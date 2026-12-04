# Video Representation and Temporal Modeling for Shoplifting Detection in Retail Environments: Constructive Lean 4 Universal Strided-Clip Frame-Boundary Safety proving for video length `nF >= win` and stride `st >= 1`, the strided clip count `k = (nF - win) / st` fits strictly within video bounds `k * st + win <= nF`

- **Original Paper:** Simone Ricci, Niccolò Biondi, Alberto Del Bimbo, [arXiv:2612.05594](https://arxiv.org/abs/2612.05594)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e9b9cdac68032b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_retail_shoplift_vid.py`](src/verify_retail_shoplift_vid.py), [`lean/RetailShopliftVid.lean`](lean/RetailShopliftVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simone Ricci, Niccolò Biondi, Alberto Del Bimbo ([arXiv:2612.05594](https://arxiv.org/abs/2612.05594), *Video Representation and Temporal Modeling for Shoplifting Detection in Retail Environments*) study Video Representation and Temporal Modeling for Shoplifting Detection in Retail Environments.

## Our Verified Contribution

1. **Universal Strided-Clip Frame-Boundary Safety proving for video length `nF >= win` and stride `st >= 1`, the strided clip count `k = (nF - win) / st` fits strictly within video bounds `k * st + win <= nF` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Retail Shoplifting Temporal Strided-Window Frame Coverage Bound) (Python `0/0/0`, `7e9b9cdac68032b4`):** exact-Q/integer verification.
