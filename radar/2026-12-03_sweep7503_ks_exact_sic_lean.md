# Sweep #7503 — Exact subtraction of electron self-interaction from the Kohn-Sham equations: Constructive Lean 4 Universal Self-Interaction Removal proving subtracting strictly positive spurious self-interaction `1 <= dSi` from raw Kohn-Sham Hartree-exchange energy `eKs` yields self-interaction-free energy `eSic` (`eSic + dSi = eKs`), satisfying `eSic < eKs` and `eKs - eSic = dSi`. (`arXiv:2611.33795`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** J. E. Ingall, Alister J. Page ([arXiv:2611.33795](https://arxiv.org/abs/2611.33795))
- **Contribution:** `contributions/2026-12-04_ks-exact-sic-lean` (#7235)
- **Verification:** Python `0/0/0` (`67f29d64022e066e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Self-Interaction Removal proving subtracting strictly positive spurious self-interaction `1 <= dSi` from raw Kohn-Sham Hartree-exchange energy `eKs` yields self-interaction-free energy `eSic` (`eSic + dSi = eKs`), satisfying `eSic < eKs` and `eKs - eSic = dSi`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Exact Kohn-Sham Electron Self-Interaction Subtraction Energy Identity) (`0/0/0`):** exact arithmetic audit (`67f29d64022e066e`).
