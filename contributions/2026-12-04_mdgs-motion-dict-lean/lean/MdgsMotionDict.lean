/-!
# MDGS Motion-Dictionary Dynamic Gaussian Splatting Parameter-Compression Bound (arXiv:2612.05465)
Original paper: The Hiep Nguyen, Thanh Trieu Le Vo, Minh Phuc Nguyen, Duc Dung Nguyen,
*MDGS: Leveraging Temporal Consistency through Motion Dictionary Learning for Dynamic Gaussian Splatting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Motion-Basis Compression Bound proving factoring `nT` per-frame motion trajectories of `nG >= 1` Gaussians onto `k < nT` shared motion-dictionary atoms strictly lowers per-Gaussian trajectory parameters `nG * k < nG * nT`:
2. Zero-axiom `[]` `(k = 32, nT = 100, nG = 1000)` MDGS dictionary kernel.
-/

theorem mdgs_motion_dict (nG k nT : Nat) (hG : 1 ≤ nG) (hBasis : k < nT) :
    nG * k < nG * nT := by
  exact Nat.mul_lt_mul_of_pos_left hBasis (by omega)

theorem mdgs_motion_kernel : 1000 * 32 < 1000 * 100 := by
  decide

#print axioms mdgs_motion_dict
#print axioms mdgs_motion_kernel
