# Sweep #4238 — It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models: Constructive Lean 4 Universal probe-attenuation gap proving whenever chat-instruct linear probe accuracy strictly drops below base-model accuracy (`pChat < pBase`), attenuation `pBase - pChat` is strictly positive and satisfies `pChat + (pBase - pChat) = pBase` (`arXiv:2612.01106`)

- **Date (UTC):** 2026-12-04T12:05:14Z
- **Original author(s):** Gaurab Panthee ([arXiv:2612.01106](https://arxiv.org/abs/2612.01106))
- **Contribution:** `contributions/2026-12-04_code-probe-chat-gap-lean` (#4135)
- **Verification:** Python `0/0/0` (`dcf59f28af2c1bd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal probe-attenuation gap proving whenever chat-instruct linear probe accuracy strictly drops below base-model accuracy (`pChat < pBase`), attenuation `pBase - pChat` is strictly positive and satisfies `pChat + (pBase - pChat) = pBase` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Chat-Instruct Code-Correctness Hidden-State Probe Attenuation Gap) (`0/0/0`):** exact arithmetic audit (`dcf59f28af2c1bd5`).
