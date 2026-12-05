# Sweep #7443 — AFM metrology for 3D high aspect ratio semiconductor structures: Constructive Lean 4 Universal Trench-Depth Visibility proving total HAR trench depth `hTr` partitioned into AFM-tip-resolved depth `hRes` and tip-dilation blind corner zone `1 <= hDead` (`hRes + hDead = hTr`) satisfies `hRes < hTr` and `hTr - hRes = hDead`. (`arXiv:2611.34507`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Hokyun Chin, Shihwei Yu, Lucas Rencker et al. ([arXiv:2611.34507](https://arxiv.org/abs/2611.34507))
- **Contribution:** `contributions/2026-12-04_afm-3d-har-met-lean` (#7181)
- **Verification:** Python `0/0/0` (`ed801f0a0be8c4a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Trench-Depth Visibility proving total HAR trench depth `hTr` partitioned into AFM-tip-resolved depth `hRes` and tip-dilation blind corner zone `1 <= hDead` (`hRes + hDead = hTr`) satisfies `hRes < hTr` and `hTr - hRes = hDead`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (3D High-Aspect-Ratio Semiconductor Trench AFM Tip-Reach Depth Partition) (`0/0/0`):** exact arithmetic audit (`ed801f0a0be8c4a3`).
