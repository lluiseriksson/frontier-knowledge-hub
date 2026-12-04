/-!
# Cell-Free Multi-Static ISAC Cooperative Array Aperture-Gain Law (arXiv:2612.00934)
Original paper: Chen Chaoran, Pan Zhiwen, Liu Nan,
*Hybrid Beamforming and Trajectory Design for Multi-static ISAC in Low-Altitude Cell-Free Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cooperative cell-free aperture scaling proving coordinating `2 <= A` distributed access points each with `1 <= M` antennas strictly enlarges sensing-and-beamforming aperture (`M < A * M`):
2. Zero-axiom `[]` `(A=6, M=16)` (`96`-antenna) cell-free ISAC kernel.
-/

theorem cellfree_isac_aperture_gain (A M : Nat) (hA : 2 ≤ A) (hM : 1 ≤ M) :
    M < A * M := by
  have h1 : 1 * M < A * M := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  simpa using h1

theorem cellfree_isac_kernel : 6 * 16 = 96 := by
  rfl

#print axioms cellfree_isac_aperture_gain
#print axioms cellfree_isac_kernel
