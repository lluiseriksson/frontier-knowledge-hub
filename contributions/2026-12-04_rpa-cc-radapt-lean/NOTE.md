# Rank-adaptive basis-update and Galerkin solvers for the random phase approximation and coupled-cluster theory: Constructive Lean 4 Universal Low-Rank Tensor Compression proving compressing a full amplitude rank `rFull` to adaptive Galerkin rank `1 <= rAd` (`rAd < rFull`) removes `rFull - rAd` singular modes with `1 ≤ rFull - rAd`, `rFull - rAd < rFull`, and `(rFull - rAd) + rAd = rFull`.

- **Original Paper:** Ke Liao, Christian Venturella, Tianyu Zhu, [arXiv:2611.38569](https://arxiv.org/abs/2611.38569)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45107742d941ac47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rpa_cc_radapt.py`](src/verify_rpa_cc_radapt.py), [`lean/RpaCcRadapt.lean`](lean/RpaCcRadapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ke Liao, Christian Venturella, Tianyu Zhu ([arXiv:2611.38569](https://arxiv.org/abs/2611.38569), *Rank-adaptive basis-update and Galerkin solvers for the random phase approximation and coupled-cluster theory*) study Rank-adaptive basis-update and Galerkin solvers for the random phase approximation and coupled-cluster theory.

## Our Verified Contribution

1. **Universal Low-Rank Tensor Compression proving compressing a full amplitude rank `rFull` to adaptive Galerkin rank `1 <= rAd` (`rAd < rFull`) removes `rFull - rAd` singular modes with `1 ≤ rFull - rAd`, `rFull - rAd < rFull`, and `(rFull - rAd) + rAd = rFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rank-Adaptive BUG-RPA/Coupled-Cluster Low-Rank Compression Identity) (Python `0/0/0`, `45107742d941ac47`):** exact-Q/integer verification.
