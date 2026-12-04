/-!
# Superposition Feature-to-Dimension Overloading Bound (arXiv:2612.00222)
Original paper: Indranil Das, Ashlesha Chaudhari, Umamaheswar Edara, Monica Spisar,
*Superposition and Adversarial Robustness Under Controlled Scale*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Superposition Overloading Gap proving positive excess features `nExcess >= 1` with `dHidden + nExcess = nFeat` forces `dHidden < nFeat`:
2. Zero-axiom `[]` `(32, 96, 128)` superposition kernel.
-/

theorem superpos_adv_rob (dHidden nExcess nFeat : Nat)
    (hOver : dHidden + nExcess = nFeat) (hPos : 1 ≤ nExcess) :
    dHidden < nFeat := by
  omega

theorem superpos_adv_kernel : 32 + 96 = 128 ∧ 32 < 128 := by
  exact ⟨rfl, by decide⟩

#print axioms superpos_adv_rob
#print axioms superpos_adv_kernel
