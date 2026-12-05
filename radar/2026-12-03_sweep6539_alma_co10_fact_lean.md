# Sweep #6539 — ALMA-FACTS I: The Fundamental CO J=1-0 Transition Survey: Constructive Lean 4 Universal CO `J -> J-1` Rotational Transition Identity proving rigid-rotor energy difference `J * (J + 1) - (J - 1) * J` equals exact `2 * J` for all `1 <= J`, with even parity `(2 * J) % 2 = 0` (`J = 1 -> 2B` for `CO J = 1-0`). (`arXiv:2612.05962`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Jin Koda, Fumi Egusa, Akihiko Hirota, Shinya Komugi, Amanda M Lee, Fumiya Maeda, Tsuyoshi Sawada ([arXiv:2612.05962](https://arxiv.org/abs/2612.05962))
- **Contribution:** `contributions/2026-12-04_alma-co10-fact-lean` (#6278)
- **Verification:** Python `0/0/0` (`385c623e33619e12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CO `J -> J-1` Rotational Transition Identity proving rigid-rotor energy difference `J * (J + 1) - (J - 1) * J` equals exact `2 * J` for all `1 <= J`, with even parity `(2 * J) % 2 = 0` (`J = 1 -> 2B` for `CO J = 1-0`). (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CO Rotational Ladder Rigid-Rotor Transition-Frequency Identity) (`0/0/0`):** exact arithmetic audit (`385c623e33619e12`).
