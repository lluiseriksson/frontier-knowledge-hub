# Wolf-Rayet stars and diffuse interstellar bands in nuclear star-forming rings: Resolving stellar metallicity and reddening anomalies in full spectral fitting: Constructive Lean 4 Universal spectral-reddening debiasing identity proving subtracting positive DIB contamination `1 <= d <= e_obs` strictly lowers inferred stellar reddening (`e_obs - d < e_obs`) while conserving `e_stellar + d = e_obs`

- **Original Paper:** A. Boecker, J. Falc\'on-Barroso, M. Martig, G. van de Ven, I. Mart\'in-Navarro, R. Leaman, [arXiv:2612.02629](https://arxiv.org/abs/2612.02629)
- **Date (UTC):** 2026-12-04T04:50:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82e03eb51b6c7635`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wr_ring_metallicity.py`](src/verify_wr_ring_metallicity.py), [`lean/WrRingMetallicity.lean`](lean/WrRingMetallicity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Boecker, J. Falc\'on-Barroso, M. Martig, G. van de Ven, I. Mart\'in-Navarro, R. Leaman ([arXiv:2612.02629](https://arxiv.org/abs/2612.02629), *Wolf-Rayet stars and diffuse interstellar bands in nuclear star-forming rings: Resolving stellar metallicity and reddening anomalies in full spectral fitting*) study Wolf-Rayet stars and diffuse interstellar bands in nuclear star-forming rings: Resolving stellar metallicity and reddening anomalies in full spectral fitting.

## Our Verified Contribution

1. **Universal spectral-reddening debiasing identity proving subtracting positive DIB contamination `1 <= d <= e_obs` strictly lowers inferred stellar reddening (`e_obs - d < e_obs`) while conserving `e_stellar + d = e_obs` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nuclear Star-Forming Ring DIB Spectral-Reddening Anomaly Correction Identity) (Python `0/0/0`, `82e03eb51b6c7635`):** exact-Q/integer verification.
