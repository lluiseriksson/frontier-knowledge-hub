# Sweep #4897 — Decoder-Predicted Skip Alignment for Multiscale Dynamics with Advection: Constructive Lean 4 Universal Advection-Shift Window Bound proving that when predicted advection displacement `v * dt` stays within skip-alignment window `wMax` (`v * dt <= wMax`), reducing velocity `v' <= v` or step `dt' <= dt` preserves `v' * dt' <= wMax` (`arXiv:2612.04779`)

- **Date (UTC):** 2026-12-04T18:59:10Z
- **Original author(s):** Alexander Khrabry, Igor Kaganovich ([arXiv:2612.04779](https://arxiv.org/abs/2612.04779))
- **Contribution:** `contributions/2026-12-04_skip-align-adv-lean` (#4751)
- **Verification:** Python `0/0/0` (`d6065360cb0faf04`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Advection-Shift Window Bound proving that when predicted advection displacement `v * dt` stays within skip-alignment window `wMax` (`v * dt <= wMax`), reducing velocity `v' <= v` or step `dt' <= dt` preserves `v' * dt' <= wMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Decoder-Predicted Skip Alignment Advection Shift-Window Bound) (`0/0/0`):** exact arithmetic audit (`d6065360cb0faf04`).
