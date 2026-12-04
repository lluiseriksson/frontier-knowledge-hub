# Sweep #3516 — A Frequency-Splitting-Based Implant-Side IC for Wireless Power Transfer and Bidirectional Communication: Constructive Lean 4 Universal over-coupled resonator splitting identity proving symmetric even/odd split frequencies `f0 - df` and `f0 + df` (`df <= f0`) satisfy exact center conservation `(f0 - df) + (f0 + df) = 2 * f0` and bandwidth separation `(f0 + df) - (f0 - df) = 2 * df` (`arXiv:2612.01064`)

- **Date (UTC):** 2026-12-04T07:17:17Z
- **Original author(s):** Yu Huang, Swarnava Ghosh, Eric Liu, Yongkang Cheng, Ping-Hsuan Hsieh, Roman Genov ([arXiv:2612.01064](https://arxiv.org/abs/2612.01064))
- **Contribution:** `contributions/2026-12-03_wpt-freq-split-ic-lean` (#3415)
- **Verification:** Python `0/0/0` (`eb20c9c8887c18a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal over-coupled resonator splitting identity proving symmetric even/odd split frequencies `f0 - df` and `f0 + df` (`df <= f0`) satisfy exact center conservation `(f0 - df) + (f0 + df) = 2 * f0` and bandwidth separation `(f0 + df) - (f0 - df) = 2 * df` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Frequency-Splitting Implant-WPT Even/Odd Mode-Symmetry Law) (`0/0/0`):** exact arithmetic audit (`eb20c9c8887c18a5`).
