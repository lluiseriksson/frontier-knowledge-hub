# Sweep #7483 — Frustration in system with intercalated and bilayer smectic structure: Constructive Lean 4 Universal Smectic Spacing Contraction proving intercalated smectic layer spacing `1 <= dInt` strictly smaller than full bilayer spacing `dBi` (`dInt < dBi`) contracts repeat period by `dBi - dInt` with `1 ≤ dBi - dInt`, `dBi - dInt < dBi`, and `(dBi - dInt) + dInt = dBi`. (`arXiv:2611.34072`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Calum J. Gibb, Claudio Flores Fernandez, Magdalena M. Majewska et al. ([arXiv:2611.34072](https://arxiv.org/abs/2611.34072))
- **Contribution:** `contributions/2026-12-04_interc-smec-fr-lean` (#7215)
- **Verification:** Python `0/0/0` (`215d21a5d4874d42`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Smectic Spacing Contraction proving intercalated smectic layer spacing `1 <= dInt` strictly smaller than full bilayer spacing `dBi` (`dInt < dBi`) contracts repeat period by `dBi - dInt` with `1 ≤ dBi - dInt`, `dBi - dInt < dBi`, and `(dBi - dInt) + dInt = dBi`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Frustrated Intercalated-vs-Bilayer Smectic Layer-Spacing Contraction Identity) (`0/0/0`):** exact arithmetic audit (`215d21a5d4874d42`).
