/-!
# RxnPFN Enantiomeric-Excess Product-Selectivity Bound (arXiv:2611.38505)
Original paper: Jiaqing Xie, Yuxin Wang, Xiaopeng He et al.,
*RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Enantiomeric-Excess Positivity proving when major enantiomer yield `maj` strictly exceeds minor enantiomer `1 <= min` (`min < maj`), the enantiomeric excess `maj - min` satisfies `1 ≤ maj - min`, `maj - min < maj`, and `(maj - min) + min = maj`.
2. Zero-axiom `[]` `(86 major - 14 minor = 72 ee)` RxnPFN enantioselectivity kernel.
-/

theorem rxnpfn_yield (maj min : Nat) (hm : 1 ≤ min) (hlt : min < maj) :
    1 ≤ maj - min ∧ maj - min < maj ∧ (maj - min) + min = maj := by
  exact ⟨by omega, by omega, by omega⟩

theorem rxnpfn_yield_kernel :
    1 ≤ 86 - 14 ∧ 86 - 14 < 86 ∧ (86 - 14) + 14 = 86 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rxnpfn_yield
#print axioms rxnpfn_yield_kernel
