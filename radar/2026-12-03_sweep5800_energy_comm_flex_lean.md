# Sweep #5800 — Explicit Flexibility Provision by Energy Communities: Envelope Quantification, Optimal Offering, and Activation: Constructive Lean 4 Universal Flexibility-Envelope Partition proving any feasible dispatch `pMin <= pAct <= pMax` satisfies `pMin <= pMax` with exact downward+upward reserve sum `(pAct - pMin) + (pMax - pAct) = pMax - pMin` (`arXiv:2612.05342`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Wicak Ananduta, Hossein Fani, Tom Cuypers, Anibal Sanjab ([arXiv:2612.05342](https://arxiv.org/abs/2612.05342))
- **Contribution:** `contributions/2026-12-04_energy-comm-flex-lean` (#5624)
- **Verification:** Python `0/0/0` (`a4b0e1faffee22bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Flexibility-Envelope Partition proving any feasible dispatch `pMin <= pAct <= pMax` satisfies `pMin <= pMax` with exact downward+upward reserve sum `(pAct - pMin) + (pMax - pAct) = pMax - pMin` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Energy-Community Flexibility Envelope Headroom Conservation) (`0/0/0`):** exact arithmetic audit (`a4b0e1faffee22bb`).
