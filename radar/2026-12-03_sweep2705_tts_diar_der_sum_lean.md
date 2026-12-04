# Sweep #2705 — Exploring Text-to-Speech as a Data Source for Speaker Diarization: Constructive Lean 4 Universal DER component monotonicity proving improving false alarm, missed speech, and confusion (`fa1 <= fa2`, `m1 <= m2`, `c1 <= c2`) lowers total DER identically (`fa1 + m1 + c1 <= fa2 + m2 + c2`) and vanishes iff all three are 0 (`arXiv:2612.01804`)

- **Date (UTC):** 2026-12-04T02:34:35Z
- **Original author(s):** Sofia Kostandian, Tatiana Timofeeva, Ivan Medennikov, Taejin Park, Nikolay Karpov, Jagadeesh Balam ([arXiv:2612.01804](https://arxiv.org/abs/2612.01804))
- **Contribution:** `contributions/2026-12-03_tts-diar-der-sum-lean` (#2630)
- **Verification:** Python `0/0/0` (`a42fac0335782eb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DER component monotonicity proving improving false alarm, missed speech, and confusion (`fa1 <= fa2`, `m1 <= m2`, `c1 <= c2`) lowers total DER identically (`fa1 + m1 + c1 <= fa2 + m2 + c2`) and vanishes iff all three are 0 (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Speaker Diarization Error Rate Additive Component Monotonicity) (`0/0/0`):** exact arithmetic audit (`a42fac0335782eb5`).
