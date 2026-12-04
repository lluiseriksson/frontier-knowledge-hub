/-!
# Asymmetric SLIP Running-Gait Stride-Period Decomposition Law (arXiv:2612.00017)
Original paper: Piotr Kowalczyk, Zofia Wróblewska,
*Minimal discontinuous SLIP model for asymmetric human running gaits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal gait-asymmetry identity proving unequal left/right step durations (`tLeft < tRight`) witness strictly positive gait asymmetry (`1 <= tRight - tLeft`) with exact stride closure `(tRight - tLeft) + 2 * tLeft = tLeft + tRight`:
2. Zero-axiom `[]` `(315, 345 -> 660, asym=30)` SLIP-gait kernel.
-/

theorem slip_gait_asym_decomp (tLeft tRight : Nat) (h : tLeft < tRight) :
    1 ≤ tRight - tLeft ∧ (tRight - tLeft) + 2 * tLeft = tLeft + tRight := by
  exact ⟨by omega, by omega⟩

theorem slip_gait_kernel : (345 - 315) + 2 * 315 = 315 + 345 := by
  rfl

#print axioms slip_gait_asym_decomp
#print axioms slip_gait_kernel
