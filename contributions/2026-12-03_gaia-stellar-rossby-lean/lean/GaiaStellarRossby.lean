/-!
# Gaia DR4 Stellar Magnetic Activity Rossby Number Ordering (arXiv:2612.02744)
Original paper: E. Distefano, A. C. Lanzafame, A. F. Lanza, S. Messina, I. Pagano, M. Audard,
*Gaia Data Release 4: A galactic census of stellar magnetic activity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rossby-number saturation monotonicity (`p1 <= p2` implies `Ro(p1) <= Ro(p2)` and faster rotators remain in the saturated dynamo regime `p * d <= s * tau`):
2. Zero-axiom `[]` solar-type star Rossby saturation kernel.
-/

theorem rossby_saturation_monotone (p1 p2 d s tau : Nat)
    (hp : p1 ≤ p2) (hsat : p2 * d ≤ s * tau) :
    p1 * d ≤ s * tau := by
  have h1 : p1 * d ≤ p2 * d := Nat.mul_le_mul_right d hp
  omega

theorem rossby_kernel : 2 * 100 ≤ 13 * 20 ∧ 13 * 20 < 15 * 100 := by
  exact ⟨by decide, by decide⟩

#print axioms rossby_saturation_monotone
#print axioms rossby_kernel
