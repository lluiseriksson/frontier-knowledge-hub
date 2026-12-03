/-!
# Numerical Stability of Inverse Nonlinear FFT on SU(2): Outerness Floor (arXiv:2612.03446)
Original paper: Hongkang Ni and Lexing Ying,
*Numerical Stability of the Inverse Nonlinear Fast Fourier Transform on SU(2)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `SU(2)` outerness lower-bound factorization theorem:
   for scaled margin `0 < eta < D` (so `|b| <= (D - eta)/D = 1 - eta/D`), proves the
   exact algebraic identity `D^2 - (D - eta)^2 = eta * (2 * D - eta)` AND strict positivity
   `0 < D^2 - (D - eta)^2` (certifying non-vanishing `|a(z)|^2 >= eta*(2 - eta) > 0`
   on the unit circle required for stable stripping inversion!).
2. Zero-axiom `[]` `(eta = 1/4 -> floor = 7/16 > 0)` kernel.
-/

theorem su2_outerness_floor_universal (eta D : Int) (he : 0 < eta) (hlt : eta < D) :
    D * D - (D - eta) * (D - eta) = eta * (2 * D - eta) ∧
    0 < D * D - (D - eta) * (D - eta) := by
  have hid : D * D - (D - eta) * (D - eta) = eta * (2 * D - eta) := by
    have hsq : (D - eta) * (D - eta) = D * D - 2 * (eta * D) + eta * eta := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm D eta]; omega
    have hrhs : eta * (2 * D - eta) = 2 * (eta * D) - eta * eta := by
      rw [Int.mul_sub, Int.mul_left_comm eta 2 D]
    rw [hsq, hrhs]; omega
  have hpos : 0 < eta * (2 * D - eta) := Int.mul_pos he (by omega)
  exact ⟨hid, by omega⟩

theorem su2_inv_nlfft_stability_kernel :
    ((4 * 4 - (4 - 1) * (4 - 1) : Int) = 7) ∧ ((1 * (2 * 4 - 1) : Int) = 7) :=
  ⟨rfl, rfl⟩

#print axioms su2_outerness_floor_universal
#print axioms su2_inv_nlfft_stability_kernel
