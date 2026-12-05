# Sweep #6449 — Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays: Constructive Lean 4 Universal PTA Signal Decomposition proving positive isotropic stochastic background power `1 <= pGWB` plus individual SMBHB continuous-wave power `1 <= pCW` strictly exceeds each component (`pGWB < pGWB + pCW ∧ pCW < pGWB + pCW`) with exact continuous-wave subtraction `(pGWB + pCW) - pGWB = pCW`. (`arXiv:2612.05433`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Kazuya Furusawa, Sachiko Kuroyanagi, Kiyotomo Ichiki ([arXiv:2612.05433](https://arxiv.org/abs/2612.05433))
- **Contribution:** `contributions/2026-12-04_pta-cw-gwb-sep-lean` (#6236)
- **Verification:** Python `0/0/0` (`8a95a8a9e5c20a1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal PTA Signal Decomposition proving positive isotropic stochastic background power `1 <= pGWB` plus individual SMBHB continuous-wave power `1 <= pCW` strictly exceeds each component (`pGWB < pGWB + pCW ∧ pCW < pGWB + pCW`) with exact continuous-wave subtraction `(pGWB + pCW) - pGWB = pCW`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Pulsar Timing Array Continuous-Wave Plus Stochastic-Background Power Split) (`0/0/0`):** exact arithmetic audit (`8a95a8a9e5c20a1b`).
