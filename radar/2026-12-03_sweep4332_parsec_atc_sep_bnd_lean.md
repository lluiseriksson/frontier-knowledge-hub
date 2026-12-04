# Sweep #4332 — PARSEC: An Agentic Harness for Air Traffic Control: Constructive Lean 4 Universal ATC separation safety proving maintaining aircraft separation `dSep` at or above regulatory minimum `dMin` (`dMin <= dSep`) guarantees exact non-negative buffer conservation (`dMin + (dSep - dMin) = dSep`) (`arXiv:2612.00879`)

- **Date (UTC):** 2026-12-04T12:05:36Z
- **Original author(s):** Arsyi Aziz, Seokbin Yoon, Alex Zongo, Iman Sharifi, Aarifah Ullah, Peng Wei ([arXiv:2612.00879](https://arxiv.org/abs/2612.00879))
- **Contribution:** `contributions/2026-12-04_parsec-atc-sep-bnd-lean` (#4229)
- **Verification:** Python `0/0/0` (`550943271dce4a86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ATC separation safety proving maintaining aircraft separation `dSep` at or above regulatory minimum `dMin` (`dMin <= dSep`) guarantees exact non-negative buffer conservation (`dMin + (dSep - dMin) = dSep`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PARSEC Air-Traffic-Control Minimum-Separation Safety Margin) (`0/0/0`):** exact arithmetic audit (`550943271dce4a86`).
