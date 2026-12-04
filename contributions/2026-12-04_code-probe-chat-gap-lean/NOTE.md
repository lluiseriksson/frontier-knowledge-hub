# It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models: Constructive Lean 4 Universal probe-attenuation gap proving whenever chat-instruct linear probe accuracy strictly drops below base-model accuracy (`pChat < pBase`), attenuation `pBase - pChat` is strictly positive and satisfies `pChat + (pBase - pChat) = pBase`

- **Original Paper:** Gaurab Panthee, [arXiv:2612.01106](https://arxiv.org/abs/2612.01106)
- **Date (UTC):** 2026-12-04T12:05:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf59f28af2c1bd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_code_probe_chat_gap.py`](src/verify_code_probe_chat_gap.py), [`lean/CodeProbeChatGap.lean`](lean/CodeProbeChatGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gaurab Panthee ([arXiv:2612.01106](https://arxiv.org/abs/2612.01106), *It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models*) study It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models.

## Our Verified Contribution

1. **Universal probe-attenuation gap proving whenever chat-instruct linear probe accuracy strictly drops below base-model accuracy (`pChat < pBase`), attenuation `pBase - pChat` is strictly positive and satisfies `pChat + (pBase - pChat) = pBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chat-Instruct Code-Correctness Hidden-State Probe Attenuation Gap) (Python `0/0/0`, `dcf59f28af2c1bd5`):** exact-Q/integer verification.
