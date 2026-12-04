# Sweep #4029 — Tracking over a Thousand Objects with Frozen SAM: Constructive Lean 4 Universal shared-encoder amortization proving encoding a frame once (`1 <= cEnc`) and decoding `2 <= N` tracked objects strictly beats per-object full encoding (`cEnc + N * cDec < N * (cEnc + cDec)`) (`arXiv:2612.01656`)

- **Date (UTC):** 2026-12-04T09:44:59Z
- **Original author(s):** Kaining Ying, Henghui Ding ([arXiv:2612.01656](https://arxiv.org/abs/2612.01656))
- **Contribution:** `contributions/2026-12-04_frozensam-1k-track-lean` (#3929)
- **Verification:** Python `0/0/0` (`45da0598c00ab1c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal shared-encoder amortization proving encoding a frame once (`1 <= cEnc`) and decoding `2 <= N` tracked objects strictly beats per-object full encoding (`cEnc + N * cDec < N * (cEnc + cDec)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Frozen-SAM Multi-Object Tracking Backbone Amortization Dominance) (`0/0/0`):** exact arithmetic audit (`45da0598c00ab1c8`).
