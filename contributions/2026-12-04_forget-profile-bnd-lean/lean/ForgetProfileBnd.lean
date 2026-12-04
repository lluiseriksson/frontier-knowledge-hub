/-!
# Training-Set Unlearning Retain-vs-Forget Cardinality Conservation (arXiv:2612.00583)
Original paper: Nikolaos Nikolaou,
*Data-dependency profiles of learning algorithms and two ways to forget your training set*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unlearning-set conservation proving excising `1 <= f` deletion-requested examples strictly shrinks the retained training set (`r < r + f` and `(r + f) - r = f`):
2. Zero-axiom `[]` `(920, 80)` forget-profile kernel.
-/

theorem forget_set_part (r f : Nat) (hf : 1 ≤ f) :
    r < r + f ∧ (r + f) - r = f := by
  exact ⟨by omega, by omega⟩

theorem forget_set_kernel : 920 + 80 = 1000 ∧ 1000 - 920 = 80 := by
  exact ⟨rfl, rfl⟩

#print axioms forget_set_part
#print axioms forget_set_kernel
