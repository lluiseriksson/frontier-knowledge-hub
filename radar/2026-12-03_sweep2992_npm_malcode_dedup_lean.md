# Sweep #2992 — A Closer Look at the Quality of NPM Dataset for Malicious Code Detection: Constructive Lean 4 Universal dataset-deduplication bound proving removing `1 <= d <= raw` duplicate malicious packages strictly shrinks true distinct test size (`raw - d < raw`) while conserving `(raw - d) + d = raw` (`arXiv:2612.00737`)

- **Date (UTC):** 2026-12-04T04:50:42Z
- **Original author(s):** Xuetao Li, Yuxia Zhang, Bohan Wang, Bihuan Chen, Yiheng Huang, Hui Liu ([arXiv:2612.00737](https://arxiv.org/abs/2612.00737))
- **Contribution:** `contributions/2026-12-03_npm-malcode-dedup-lean` (#2901)
- **Verification:** Python `0/0/0` (`b90dc47fb956b706`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dataset-deduplication bound proving removing `1 <= d <= raw` duplicate malicious packages strictly shrinks true distinct test size (`raw - d < raw`) while conserving `(raw - d) + d = raw` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NPM Malicious-Package Dataset Deduplication True-Sample Reduction Bound) (`0/0/0`):** exact arithmetic audit (`b90dc47fb956b706`).
