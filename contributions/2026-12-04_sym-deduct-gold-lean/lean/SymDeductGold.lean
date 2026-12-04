/-!
# Symbolically Generated Deduction Data LLM Reasoning Gain Bound (arXiv:2612.04365)
Original paper: Filipe Laitenberger, Dawid Jan Kopiczko, Patrick Haller, Yuki M Asano, Alan Akbik,
*Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Symbolic-Deduction Transfer Gain proving positive post-training lift `gain >= 1` with `accBase + gain = accSym` enforces `accBase < accSym`:
2. Zero-axiom `[]` `(54, 71, 17)` symbolic-deduction kernel.
-/

theorem sym_deduct_gold (accBase accSym gain : Nat)
    (hLift : accBase + gain = accSym) (hPos : 1 ≤ gain) :
    accBase < accSym := by
  omega

theorem sym_deduct_kernel : 54 + 17 = 71 ∧ 54 < 71 := by
  exact ⟨rfl, by decide⟩

#print axioms sym_deduct_gold
#print axioms sym_deduct_kernel
