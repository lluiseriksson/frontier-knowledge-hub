# Sweep #7844 — Deep Learning Recognition of Gravitational Waves from Three-Dimensional Core-Collapse Supernova Simulations: Fourier and Hilbert-Huang Representations: Constructive Lean 4 Universal Dual-Spectrogram Classifier Split proving combined CCSN detection score `sTot` decomposed into Hilbert-Huang instantaneous-frequency weight `1 <= sHht` and STFT Fourier spectrogram weight `1 <= sFft` (`sHht + sFft = sTot`) satisfies `2 <= sTot`, `sHht < sTot`, and `sTot - sHht = sFft`. (`arXiv:2611.36152`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Yusuke Sakai, Takahiro S. Yamamoto, Christopher Alléné et al. ([arXiv:2611.36152](https://arxiv.org/abs/2611.36152))
- **Contribution:** `contributions/2026-12-04_ccsn-gw-hhtcnn-lean` (#7576)
- **Verification:** Python `0/0/0` (`6a323c38cbccddbd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Dual-Spectrogram Classifier Split proving combined CCSN detection score `sTot` decomposed into Hilbert-Huang instantaneous-frequency weight `1 <= sHht` and STFT Fourier spectrogram weight `1 <= sFft` (`sHht + sFft = sTot`) satisfies `2 <= sTot`, `sHht < sTot`, and `sTot - sHht = sFft`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Core-Collapse Supernova GW Recognition Hilbert-Huang vs Fourier Fusion Weight) (`0/0/0`):** exact arithmetic audit (`6a323c38cbccddbd`).
