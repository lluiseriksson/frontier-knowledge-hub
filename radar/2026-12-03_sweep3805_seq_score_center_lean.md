# Sweep #3805 — Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning: Constructive Lean 4 Universal score-centering invariance proving for any pair of sequence rewards `(r1, r2)` with exact mean `m` (`r1 + r2 = 2 * m`), centered advantages sum identically to zero (`(r1 - m) + (r2 - m) = 0`) and remain invariant under uniform reward shifts `c` (`(r1 + c) - (m + c) = r1 - m`) on `Int` (`arXiv:2612.02448`)

- **Date (UTC):** 2026-12-04T09:44:08Z
- **Original author(s):** Ruixiang Zhang ([arXiv:2612.02448](https://arxiv.org/abs/2612.02448))
- **Contribution:** `contributions/2026-12-04_seq-score-center-lean` (#3705)
- **Verification:** Python `0/0/0` (`6d6c317920cca6cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal score-centering invariance proving for any pair of sequence rewards `(r1, r2)` with exact mean `m` (`r1 + r2 = 2 * m`), centered advantages sum identically to zero (`(r1 - m) + (r2 - m) = 0`) and remain invariant under uniform reward shifts `c` (`(r1 + c) - (m + c) = r1 - m`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Off-Policy LLM RL Sequence-Level Score-Centering Exact Zero-Sum Identity) (`0/0/0`):** exact arithmetic audit (`6d6c317920cca6cd`).
