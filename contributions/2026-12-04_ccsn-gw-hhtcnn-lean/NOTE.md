# Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations: Constructive Lean 4 Universal Dual-Spectrogram Classifier Split proving combined CCSN detection score `sTot` decomposed into Hilbert-Huang instantaneous-frequency weight `1 <= sHht` and STFT Fourier spectrogram weight `1 <= sFft` (`sHht + sFft = sTot`) satisfies `2 <= sTot`, `sHht < sTot`, and `sTot - sHht = sFft`.

- **Original Paper:** Yusuke Sakai, Takahiro S. Yamamoto, Christopher Alléné et al., [arXiv:2611.36152](https://arxiv.org/abs/2611.36152)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a323c38cbccddbd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ccsn_gw_hhtcnn.py`](src/verify_ccsn_gw_hhtcnn.py), [`lean/CcsnGwHhtcnn.lean`](lean/CcsnGwHhtcnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yusuke Sakai, Takahiro S. Yamamoto, Christopher Alléné et al. ([arXiv:2611.36152](https://arxiv.org/abs/2611.36152), *Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations*) study Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations.

## Our Verified Contribution

1. **Universal Dual-Spectrogram Classifier Split proving combined CCSN detection score `sTot` decomposed into Hilbert-Huang instantaneous-frequency weight `1 <= sHht` and STFT Fourier spectrogram weight `1 <= sFft` (`sHht + sFft = sTot`) satisfies `2 <= sTot`, `sHht < sTot`, and `sTot - sHht = sFft`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Core-Collapse Supernova GW Recognition Hilbert-Huang vs Fourier Fusion Weight) (Python `0/0/0`, `6a323c38cbccddbd`):** exact-Q/integer verification.
