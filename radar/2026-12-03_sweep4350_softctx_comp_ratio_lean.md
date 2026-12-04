# Sweep #4350 — How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training: Constructive Lean 4 Universal soft-compression dominance proving compressing each of `1 <= P` knowledge passages from `mRaw` text tokens into `mSoft < mRaw` continuous memory tokens strictly shrinks attention length (`P * mSoft < P * mRaw`) (`arXiv:2612.00825`)

- **Date (UTC):** 2026-12-04T12:05:40Z
- **Original author(s):** Yu-Chi Lin, Pin-Zu Li, Keng-Chi Liu, Yun-Nung Chen ([arXiv:2612.00825](https://arxiv.org/abs/2612.00825))
- **Contribution:** `contributions/2026-12-04_softctx-comp-ratio-lean` (#4247)
- **Verification:** Python `0/0/0` (`e899a0720c9c434e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal soft-compression dominance proving compressing each of `1 <= P` knowledge passages from `mRaw` text tokens into `mSoft < mRaw` continuous memory tokens strictly shrinks attention length (`P * mSoft < P * mRaw`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Soft Context Compression Test-Time Refinement Token Dominance) (`0/0/0`):** exact arithmetic audit (`e899a0720c9c434e`).
