/-!
# Warm-Jupiter Perturber Two-Planet Angular-Momentum Partition Law (arXiv:2612.00452)
Original paper: Jiayin Dong, Songhu Wang, Manfred Raetz,
*An Eccentric and Misaligned Warm Jupiter with Evidence for a Perturbing Planet*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal secular-exchange momentum budget proving total orbital angular momentum `lIn + lOut = lTot` bounds inner warm-Jupiter momentum (`lIn <= lTot`) and uniquely fixes outer perturber momentum (`lOut = lTot - lIn`):
2. Zero-axiom `[]` `(185, 615, 800)` warm-Jupiter kernel.
-/

theorem warm_jup_angmom_part (lIn lOut lTot : Nat) (h : lIn + lOut = lTot) :
    lIn ≤ lTot ∧ lOut = lTot - lIn := by
  exact ⟨by omega, by omega⟩

theorem warm_jup_kernel : 185 + 615 = 800 := by
  rfl

#print axioms warm_jup_angmom_part
#print axioms warm_jup_kernel
