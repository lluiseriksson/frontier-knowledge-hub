# Sweep #4460 — Measuring Session State Recovery for Crashed LLM Agents: Constructive Lean 4 Universal Session-State Recovery Conservation proving recovered plus lost state tokens `nRec + nLost = nTotal` implies `nRec <= nTotal ∧ nTotal - nRec = nLost` (`arXiv:2612.00477`)

- **Date (UTC):** 2026-12-04T12:06:05Z
- **Original author(s):** Sahil Suneja, Evaline Ju, Maia Iyer, Malgorzata Steinder, Fabio Oliveira ([arXiv:2612.00477](https://arxiv.org/abs/2612.00477))
- **Contribution:** `contributions/2026-12-04_crash-sess-recov-lean` (#4357)
- **Verification:** Python `0/0/0` (`03b55e436f738e6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Session-State Recovery Conservation proving recovered plus lost state tokens `nRec + nLost = nTotal` implies `nRec <= nTotal ∧ nTotal - nRec = nLost` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Crashed LLM Agent Session State Recovery Conservation) (`0/0/0`):** exact arithmetic audit (`03b55e436f738e6a`).
