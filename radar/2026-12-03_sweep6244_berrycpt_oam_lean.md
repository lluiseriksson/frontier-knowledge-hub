# Sweep #6244 — BerryCPT: A perturbation-theory code for the Berry curvature and orbital angular momentum of Bloch states in first-principles calculations: Constructive Lean 4 Universal Kubo-Formula Pair Positivity proving `1 <= nOcc < nTot` occupied/total Bloch bands generate strictly positive interband perturbation pairs `1 <= nOcc * (nTot - nOcc)` while conserving band count `nOcc + (nTot - nOcc) = nTot`. (`arXiv:2612.06019`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Andres F. Gomez-Bastidas, Peter Blaha, Oleg Rubel ([arXiv:2612.06019](https://arxiv.org/abs/2612.06019))
- **Contribution:** `contributions/2026-12-04_berrycpt-oam-lean` (#6031)
- **Verification:** Python `0/0/0` (`dc79778519bb973d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Kubo-Formula Pair Positivity proving `1 <= nOcc < nTot` occupied/total Bloch bands generate strictly positive interband perturbation pairs `1 <= nOcc * (nTot - nOcc)` while conserving band count `nOcc + (nTot - nOcc) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (BerryCPT Interband Perturbation-Theory Occupied-Unoccupied Pair Count) (`0/0/0`):** exact arithmetic audit (`dc79778519bb973d`).
