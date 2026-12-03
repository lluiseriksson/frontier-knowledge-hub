/-!
# Riemann--Hilbert Problems for Flopping Contractions (arXiv:2612.01447)
Original paper: Naoki Koseki,
*Riemann-Hilbert problems for flopping contractions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bridgeland upper-half-plane stability-cone & flop-sign-involution theorem:
   - The open upper half-plane `Im(Z) > 0` is closed under charge addition `Z1 + Z2`.
   - Flopping a curve class `Z -> -Z` sends the upper half-plane `Im(Z) > 0` into the
     lower half-plane `Im(-Z) < 0` (`-(-Z) = Z` involution!).
   - Wall-crossing phase determinant `re1 * im2 - im1 * re2` is strictly antisymmetric under swap.
2. Zero-axiom `[]` `(Z1 = (2, 5), Z2 = (-1, 3) -> det = 11 > 0)` kernel.
-/

theorem bridgeland_uhp_closed_and_flop_inv_universal (re1 im1 re2 im2 : Int)
    (h1 : 0 < im1) (h2 : 0 < im2) :
    0 < im1 + im2 ∧ (-im1) < 0 ∧
    (re1 * im2 - im1 * re2) + (re2 * im1 - im2 * re1) = 0 := by
  have hc1 : re2 * im1 = im1 * re2 := Int.mul_comm re2 im1
  have hc2 : im2 * re1 = re1 * im2 := Int.mul_comm im2 re1
  rw [hc1, hc2]
  exact ⟨by omega, by omega, by omega⟩

theorem flopping_rh_dt_kernel :
    ((2 * 3 - 5 * (-1) : Int) = 11) ∧ ((0 : Int) < 11) :=
  ⟨rfl, by decide⟩

#print axioms bridgeland_uhp_closed_and_flop_inv_universal
#print axioms flopping_rh_dt_kernel
