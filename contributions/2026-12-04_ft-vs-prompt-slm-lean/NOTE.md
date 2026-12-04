# When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks: Constructive Lean 4 Universal Fine-Tuning Amortization Break-Even proving that when fine-tuned inference saves `save` per query (`cFtInf + save = cPrInf`) and query volume `n` satisfies `cTrain < n * save`, fine-tuning strictly undercuts few-shot prompting `cTrain + n * cFtInf < n * cPrInf`

- **Original Paper:** Urs Spiegelhalter, Jörg K.H. Franke, Frank Hutter, [arXiv:2612.05231](https://arxiv.org/abs/2612.05231)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da18584dbd2f53b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ft_vs_prompt_slm.py`](src/verify_ft_vs_prompt_slm.py), [`lean/FtVsPromptSlm.lean`](lean/FtVsPromptSlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Urs Spiegelhalter, Jörg K.H. Franke, Frank Hutter ([arXiv:2612.05231](https://arxiv.org/abs/2612.05231), *When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks*) study When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks.

## Our Verified Contribution

1. **Universal Fine-Tuning Amortization Break-Even proving that when fine-tuned inference saves `save` per query (`cFtInf + save = cPrInf`) and query volume `n` satisfies `cTrain < n * save`, fine-tuning strictly undercuts few-shot prompting `cTrain + n * cFtInf < n * cPrInf` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fine-Tuning vs Prompting Small-Language-Model Cost Break-Even Theorem) (Python `0/0/0`, `da18584dbd2f53b5`):** exact-Q/integer verification.
