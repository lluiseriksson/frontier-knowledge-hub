# Wannier-Based Low-Energy Electronic Structure Analysis of $λ$-(STF)$_2$GaCl$_4$: Constructive Lean 4 Universal Wannier Downfolding proving total DFT Kohn-Sham bands `nTot` partitioned into active frontier molecular Wannier orbitals `1 <= nWan` and integrated-out remote bands `nRem` (`nWan + nRem = nTot`) satisfies `nRem < nTot` and `nTot - nWan = nRem`.

- **Original Paper:** Arifa D. Agustin, Aulia A. Firdaus, Fathan M. Santana et al., [arXiv:2611.34000](https://arxiv.org/abs/2611.34000)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2bd8b6e76cc4a731`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stf_gacl4_wan.py`](src/verify_stf_gacl4_wan.py), [`lean/StfGacl4Wan.lean`](lean/StfGacl4Wan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arifa D. Agustin, Aulia A. Firdaus, Fathan M. Santana et al. ([arXiv:2611.34000](https://arxiv.org/abs/2611.34000), *Wannier-Based Low-Energy Electronic Structure Analysis of $λ$-(STF)$_2$GaCl$_4$*) study Wannier-Based Low-Energy Electronic Structure Analysis of $λ$-(STF)$_2$GaCl$_4$.

## Our Verified Contribution

1. **Universal Wannier Downfolding proving total DFT Kohn-Sham bands `nTot` partitioned into active frontier molecular Wannier orbitals `1 <= nWan` and integrated-out remote bands `nRem` (`nWan + nRem = nTot`) satisfies `nRem < nTot` and `nTot - nWan = nRem`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Organic Conductor lambda-(STF)2GaCl4 Active-Wannier vs High-Energy Band Downfolding) (Python `0/0/0`, `2bd8b6e76cc4a731`):** exact-Q/integer verification.
