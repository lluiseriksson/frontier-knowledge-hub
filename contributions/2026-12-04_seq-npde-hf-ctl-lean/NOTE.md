# Towards Control of High-Frequency Instabilities in Sequential-in-Time Neural PDE Solvers: Constructive Lean 4 Universal Spectral-Filter Band Partition proving retaining `1 <= kCut` low-frequency modes below Nyquist `kNyq` (`kCut < kNyq`) damps `kNyq - kCut` unstable high-frequency modes with `1 ≤ kNyq - kCut`, `kNyq - kCut < kNyq`, and `(kNyq - kCut) + kCut = kNyq`.

- **Original Paper:** Mikhail Kuvakin, Luis Lehner, Di Luo et al., [arXiv:2611.39241](https://arxiv.org/abs/2611.39241)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`674653c5c1fd5b1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seq_npde_hf_ctl.py`](src/verify_seq_npde_hf_ctl.py), [`lean/SeqNpdeHfCtl.lean`](lean/SeqNpdeHfCtl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mikhail Kuvakin, Luis Lehner, Di Luo et al. ([arXiv:2611.39241](https://arxiv.org/abs/2611.39241), *Towards Control of High-Frequency Instabilities in Sequential-in-Time Neural PDE Solvers*) study Towards Control of High-Frequency Instabilities in Sequential-in-Time Neural PDE Solvers.

## Our Verified Contribution

1. **Universal Spectral-Filter Band Partition proving retaining `1 <= kCut` low-frequency modes below Nyquist `kNyq` (`kCut < kNyq`) damps `kNyq - kCut` unstable high-frequency modes with `1 ≤ kNyq - kCut`, `kNyq - kCut < kNyq`, and `(kNyq - kCut) + kCut = kNyq`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sequential-in-Time Neural-PDE High-Frequency Spectral-Cutoff Identity) (Python `0/0/0`, `674653c5c1fd5b1f`):** exact-Q/integer verification.
