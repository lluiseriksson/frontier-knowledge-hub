# Sweep #5106 — Garbage In, Verified Out When the Verifier Is Wrong: Constructive Lean 4 Universal Faulty-Verifier Precision Loss proving that any positive false-acceptance count `nFp >= 1` inside verifier-approved outputs (`nTp + nFp = nAcc`) strictly degrades certified precision below 100% (`nTp < nAcc ∧ nAcc - nTp = nFp`) (`arXiv:2612.05155`)

- **Date (UTC):** 2026-12-04T19:00:22Z
- **Original author(s):** Kervin Joshua Lucas, Inhi Kim ([arXiv:2612.05155](https://arxiv.org/abs/2612.05155))
- **Contribution:** `contributions/2026-12-04_garb-in-ver-out-lean` (#4960)
- **Verification:** Python `0/0/0` (`e4f32f59b6ff34b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Faulty-Verifier Precision Loss proving that any positive false-acceptance count `nFp >= 1` inside verifier-approved outputs (`nTp + nFp = nAcc`) strictly degrades certified precision below 100% (`nTp < nAcc ∧ nAcc - nTp = nFp`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Garbage In, Verified Out Faulty-Verifier False-Acceptance Pollution Bound) (`0/0/0`):** exact arithmetic audit (`e4f32f59b6ff34b0`).
