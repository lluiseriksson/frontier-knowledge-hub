# Sweep #6614 — Complementary-Set Peak-Sidelobe Waveform Design for Multiuser MIMO-ISAC: Constructive Lean 4 Universal Peak-Sidelobe Suppression Margin proving bounded peak sidelobe `1 <= psl < mainL` below autocorrelation mainlobe guarantees strictly positive dynamic range `1 <= mainL - psl ∧ mainL - psl < mainL` with `psl + (mainL - psl) = mainL`. (`arXiv:2612.05135`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Matin Motavali-Bashi, Omid Rezaei, Mohammad Mahdi Naghsh, Seyed Mohammad Karbasi ([arXiv:2612.05135](https://arxiv.org/abs/2612.05135))
- **Contribution:** `contributions/2026-12-04_cs-psl-isac-wf-lean` (#6353)
- **Verification:** Python `0/0/0` (`dbf96f82af128d47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Peak-Sidelobe Suppression Margin proving bounded peak sidelobe `1 <= psl < mainL` below autocorrelation mainlobe guarantees strictly positive dynamic range `1 <= mainL - psl ∧ mainL - psl < mainL` with `psl + (mainL - psl) = mainL`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Complementary-Set MIMO-ISAC Mainlobe-to-Peak-Sidelobe Clearance Identity) (`0/0/0`):** exact arithmetic audit (`dbf96f82af128d47`).
