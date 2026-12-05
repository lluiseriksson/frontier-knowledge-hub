# Sweep #7382 — A Minimal Masked Diffusion Language Model as an Associative Memory: Constructive Lean 4 Universal Masked-Sequence Partition proving sequence length `nTot` partitioned into unmasked associative-cue tokens `nVis` and masked diffusion targets `1 <= nMsk` (`nVis + nMsk = nTot`) satisfies `nVis < nTot` and `nTot - nVis = nMsk`. (`arXiv:2611.36479`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Filippo Elgorni, Carlo Lucibello ([arXiv:2611.36479](https://arxiv.org/abs/2611.36479))
- **Contribution:** `contributions/2026-12-04_mask-diff-assoc-lean` (#7120)
- **Verification:** Python `0/0/0` (`813c06e7d9754e24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Masked-Sequence Partition proving sequence length `nTot` partitioned into unmasked associative-cue tokens `nVis` and masked diffusion targets `1 <= nMsk` (`nVis + nMsk = nTot`) satisfies `nVis < nTot` and `nTot - nVis = nMsk`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Masked Diffusion Language-Model Visible-Cue vs Masked-Target Token Partition) (`0/0/0`):** exact arithmetic audit (`813c06e7d9754e24`).
