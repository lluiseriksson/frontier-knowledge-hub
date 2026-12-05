# Sweep #6362 — Disentanglers.jl --- Algorithms, Applications, and Profiling at Scale: Constructive Lean 4 Universal Disentangler Memory Drop proving reducing MPS bond dimension `1 <= chiDis < chiRaw` strictly shrinks per-site tensor memory `chiDis * chiDis < chiRaw * chiRaw` while preserving positive bond gap `1 <= chiRaw - chiDis`. (`arXiv:2612.06071`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Amit Jamadagni, Eugene Dumitrescu ([arXiv:2612.06071](https://arxiv.org/abs/2612.06071))
- **Contribution:** `contributions/2026-12-04_disent-jl-prof-lean` (#6149)
- **Verification:** Python `0/0/0` (`569228875713325b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Disentangler Memory Drop proving reducing MPS bond dimension `1 <= chiDis < chiRaw` strictly shrinks per-site tensor memory `chiDis * chiDis < chiRaw * chiRaw` while preserving positive bond gap `1 <= chiRaw - chiDis`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Disentanglers.jl Bond-Dimension Compression Quadratic Memory Reduction) (`0/0/0`):** exact arithmetic audit (`569228875713325b`).
