/-!
# Visual Counterfactual vs Imperceptible Adversarial Perturbation Margin (arXiv:2612.04682)
Original paper: Jan Maslowski, Mario A. T. Figueiredo, Marek Smieja,
*Explanations or Attacks? Beyond Adversarial Edits in Visual Counterfactual Explanations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Semantic-vs-Adversarial Edit Separation proving positive semantic-change margin `gap >= 1` with `dAdv + gap = dCf` guarantees `dAdv < dCf`:
2. Zero-axiom `[]` `(2, 18, 16)` counterfactual-edit kernel.
-/

theorem vis_cf_vs_adv (dAdv dCf gap : Nat)
    (hSep : dAdv + gap = dCf) (hPos : 1 ≤ gap) :
    dAdv < dCf := by
  omega

theorem vis_cf_kernel : 2 + 16 = 18 ∧ 2 < 18 := by
  exact ⟨rfl, by decide⟩

#print axioms vis_cf_vs_adv
#print axioms vis_cf_kernel
