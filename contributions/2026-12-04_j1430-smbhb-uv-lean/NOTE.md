# HST Ultraviolet Spectroscopic and Multi-band Imaging Constraints on the Candidate Coalescing Supermassive Black Hole Binary SDSS J1430+2303: Constructive Lean 4 Universal Nuclear-Host UV Split proving total UV/optical flux `fTot` decomposed into nuclear AGN core `fAgn` and extended host galaxy `1 <= fHost` (`fAgn + fHost = fTot`) satisfies `fAgn < fTot` and `fTot - fAgn = fHost`.

- **Original Paper:** Arran C. Gross, Xin Liu, Liam Nolan, [arXiv:2611.35381](https://arxiv.org/abs/2611.35381)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`498baf2ae6a704e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_j1430_smbhb_uv.py`](src/verify_j1430_smbhb_uv.py), [`lean/J1430SmbhbUv.lean`](lean/J1430SmbhbUv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arran C. Gross, Xin Liu, Liam Nolan ([arXiv:2611.35381](https://arxiv.org/abs/2611.35381), *HST Ultraviolet Spectroscopic and Multi-band Imaging Constraints on the Candidate Coalescing Supermassive Black Hole Binary SDSS J1430+2303*) study HST Ultraviolet Spectroscopic and Multi-band Imaging Constraints on the Candidate Coalescing Supermassive Black Hole Binary SDSS J1430+2303.

## Our Verified Contribution

1. **Universal Nuclear-Host UV Split proving total UV/optical flux `fTot` decomposed into nuclear AGN core `fAgn` and extended host galaxy `1 <= fHost` (`fAgn + fHost = fTot`) satisfies `fAgn < fTot` and `fTot - fAgn = fHost`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SDSS J1430+2303 Candidate SMBHB HST UV Nuclear-vs-Host Flux Decomposition) (Python `0/0/0`, `498baf2ae6a704e8`):** exact-Q/integer verification.
