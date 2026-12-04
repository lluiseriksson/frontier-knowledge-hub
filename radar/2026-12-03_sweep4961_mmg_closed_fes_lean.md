# Sweep #4961 — Dynamic Mechanomyography Analysis for Muscle-State-Aware Closed-Loop Functional Electrical Stimulation: Constructive Lean 4 Universal Closed-Loop FES Safety-Envelope Bound proving clamping any stimulation command `iCmd` to `[iMin, iMax]` via `min iMax (max iMin iCmd)` satisfies `iMin <= clamped ∧ clamped <= iMax` whenever `iMin <= iMax` (`arXiv:2612.04904`)

- **Date (UTC):** 2026-12-04T18:59:32Z
- **Original author(s):** Xiao Jin, Cong Liub, Bo Xiao, Zhenhua Yu ([arXiv:2612.04904](https://arxiv.org/abs/2612.04904))
- **Contribution:** `contributions/2026-12-04_mmg-closed-fes-lean` (#4815)
- **Verification:** Python `0/0/0` (`ca986b340ee6c9d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Closed-Loop FES Safety-Envelope Bound proving clamping any stimulation command `iCmd` to `[iMin, iMax]` via `min iMax (max iMin iCmd)` satisfies `iMin <= clamped ∧ clamped <= iMax` whenever `iMin <= iMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MMG Muscle-State-Aware Closed-Loop FES Safe-Envelope Clamping Bound) (`0/0/0`):** exact arithmetic audit (`ca986b340ee6c9d0`).
