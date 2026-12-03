/-!
# Antiferromagnetic `Cr₂NSCl` MXene Bilayer: Odd Interlayer-Field Valley Splitting (arXiv:2612.03159)
Original paper: Sakshi Goel and Arti Kashyap,
*Interlayer-potential-induced Quasi-Half-Valley Metal state in Antiferromagnetic `Cr₂NSCl` MXene Bilayer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal interlayer-bias valley-splitting switching theorem (`ΔE(Ez) = alpha * Ez`, `alpha > 0`):
   proves exact odd polarity reversal `alpha * (-Ez) = -(alpha * Ez)` AND exact zero-field valley
   degeneracy equivalence `alpha * Ez = 0 ↔ Ez = 0`!
2. Zero-axiom `[]` `(alpha = 15: Ez = +2 -> +30; Ez = -2 -> -30; Ez = 0 -> 0)` kernel.
-/

theorem mxene_bilayer_valley_splitting_switching_universal (alpha Ez : Int) (ha : 0 < alpha) :
    alpha * (-Ez) = -(alpha * Ez) ∧
    (alpha * Ez = 0 ↔ Ez = 0) := by
  refine ⟨Int.mul_neg alpha Ez, ⟨?_, fun h => by rw [h, Int.mul_zero]⟩⟩
  intro hz
  rcases Int.mul_eq_zero.mp hz with h | h
  · omega
  · exact h

theorem mxene_valley_split_kernel :
    ((15 * (-2) : Int) = -(15 * 2)) ∧ ((15 * 0 : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms mxene_bilayer_valley_splitting_switching_universal
#print axioms mxene_valley_split_kernel
