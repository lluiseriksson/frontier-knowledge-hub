/-!
# Fine-Tuning vs Prompting Small-Language-Model Cost Break-Even Theorem (arXiv:2612.05231)
Original paper: Urs Spiegelhalter, Jorg K.H. Franke, Frank Hutter,
*When Does Fine-Tuning Overtake Prompting? An Accuracy and Cost Analysis of Small Language Models on Narrow Tasks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fine-Tuning Amortization Break-Even proving that when fine-tuned inference saves `save` per query (`cFtInf + save = cPrInf`) and query volume `n` satisfies `cTrain < n * save`, fine-tuning strictly undercuts few-shot prompting `cTrain + n * cFtInf < n * cPrInf`:
2. Zero-axiom `[]` `(cTrain = 500, cFtInf = 1, save = 5, cPrInf = 6, n = 120)` SLM break-even kernel.
-/

theorem ft_vs_prompt_slm (cTrain cFtInf save cPrInf n : Nat)
    (hSav : cFtInf + save = cPrInf) (hVol : cTrain < n * save) :
    cTrain + n * cFtInf < n * cPrInf := by
  have hDist : n * cPrInf = n * cFtInf + n * save := by
    rw [← hSav, Nat.mul_add]
  omega

theorem ft_vs_prompt_kernel : 500 + 120 * 1 < 120 * 6 := by
  decide

#print axioms ft_vs_prompt_slm
#print axioms ft_vs_prompt_kernel
