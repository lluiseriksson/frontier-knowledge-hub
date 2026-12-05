# Sweep #5761 — LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration: Constructive Lean 4 Universal Diffusion-Cache Acceleration proving computing full features on `kComp < T` steps and reusing cached activations (`cCa < cFl`) on `T - kComp` steps strictly lowers total denoising cost `kComp * cFl + (T - kComp) * cCa < T * cFl` (`arXiv:2612.06318`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Mian-Heng Shan, Cheng-De Fan, Cheng-Yu Yang, Cheng-Kuan Lin, Yu-Chee Tseng, Yu-Lun Liu ([arXiv:2612.06318](https://arxiv.org/abs/2612.06318))
- **Contribution:** `contributions/2026-12-04_liteca-diff-ca-lean` (#5585)
- **Verification:** Python `0/0/0` (`df2eb133636ce556`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Diffusion-Cache Acceleration proving computing full features on `kComp < T` steps and reusing cached activations (`cCa < cFl`) on `T - kComp` steps strictly lowers total denoising cost `kComp * cFl + (T - kComp) * cCa < T * cFl` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LiteCa Diffusion Feature-Caching Trajectory Compute-Savings Identity) (`0/0/0`):** exact arithmetic audit (`df2eb133636ce556`).
