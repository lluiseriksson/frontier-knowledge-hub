# Onset of Ferromagnetic Order in Ising Chains: Constructive Lean 4 Universal Ferromagnetic Imbalance Positivity proving when majority up-spins `nUp` strictly exceed minority down-spins `1 <= nDn` (`nDn < nUp`), net magnetization `nUp - nDn` satisfies `1 ≤ nUp - nDn`, `nUp - nDn < nUp`, and `(nUp - nDn) + nDn = nUp`.

- **Original Paper:** Qihang Wang, Zhiyi Li, Kun Chen et al., [arXiv:2611.41391](https://arxiv.org/abs/2611.41391)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5af5d1e18cac88d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ising_fm_onset.py`](src/verify_ising_fm_onset.py), [`lean/IsingFmOnset.lean`](lean/IsingFmOnset.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qihang Wang, Zhiyi Li, Kun Chen et al. ([arXiv:2611.41391](https://arxiv.org/abs/2611.41391), *Onset of Ferromagnetic Order in Ising Chains*) study Onset of Ferromagnetic Order in Ising Chains.

## Our Verified Contribution

1. **Universal Ferromagnetic Imbalance Positivity proving when majority up-spins `nUp` strictly exceed minority down-spins `1 <= nDn` (`nDn < nUp`), net magnetization `nUp - nDn` satisfies `1 ≤ nUp - nDn`, `nUp - nDn < nUp`, and `(nUp - nDn) + nDn = nUp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ising-Chain Ferromagnetic-Order Net-Magnetization Contrast Bound) (Python `0/0/0`, `f5af5d1e18cac88d`):** exact-Q/integer verification.
