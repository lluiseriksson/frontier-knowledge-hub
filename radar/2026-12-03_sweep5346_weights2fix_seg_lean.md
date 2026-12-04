# Sweep #5346 — Weights2Fix: Training-free maintenance of infrastructure segmentation networks by an LLM agent that edits their weights: Constructive Lean 4 Universal Weight-Edit Rollback Soundness proving applying two sequential LLM weight edits `dw1`, `dw2` over `Int` and reverting them strictly restores the certified baseline infrastructure model `((w0 + dw1 + dw2) - dw2) - dw1 = w0` (`arXiv:2612.05434`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Aisha Ajmal, Elyas Asadi Shamsabadi, Luming Shen, Daniel Dias-da-Costa ([arXiv:2612.05434](https://arxiv.org/abs/2612.05434))
- **Contribution:** `contributions/2026-12-04_weights2fix-seg-lean` (#5182)
- **Verification:** Python `0/0/0` (`c0ead44e9b71e2b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Weight-Edit Rollback Soundness proving applying two sequential LLM weight edits `dw1`, `dw2` over `Int` and reverting them strictly restores the certified baseline infrastructure model `((w0 + dw1 + dw2) - dw2) - dw1 = w0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Weights2Fix Training-Free Weight-Editing Safe-Rollback Invertibility) (`0/0/0`):** exact arithmetic audit (`c0ead44e9b71e2b4`).
