# Sweep #5234 — When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks: Constructive Lean 4 Universal Fine-Tuning Amortization Break-Even proving that when fine-tuned inference saves `save` per query (`cFtInf + save = cPrInf`) and query volume `n` satisfies `cTrain < n * save`, fine-tuning strictly undercuts few-shot prompting `cTrain + n * cFtInf < n * cPrInf` (`arXiv:2612.05231`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Urs Spiegelhalter, Jörg K.H. Franke, Frank Hutter ([arXiv:2612.05231](https://arxiv.org/abs/2612.05231))
- **Contribution:** `contributions/2026-12-04_ft-vs-prompt-slm-lean` (#5070)
- **Verification:** Python `0/0/0` (`da18584dbd2f53b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Fine-Tuning Amortization Break-Even proving that when fine-tuned inference saves `save` per query (`cFtInf + save = cPrInf`) and query volume `n` satisfies `cTrain < n * save`, fine-tuning strictly undercuts few-shot prompting `cTrain + n * cFtInf < n * cPrInf` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fine-Tuning vs Prompting Small-Language-Model Cost Break-Even Theorem) (`0/0/0`):** exact arithmetic audit (`da18584dbd2f53b5`).
