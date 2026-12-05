/-!
# Local-Structure Time-Resolution Frame-Count Gain Identity (arXiv:2612.05344)
Original paper: Rana Hossain, Koji Ohara, Koki Muraoka, Satoshi Hiroi, Maxence Vigier, Michael J. Pitcher, Akira Miura,
*Overcoming the tradeoff between time-resolution and reliability in local structure determination*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Acquisition-Resolution Gain proving shorter reliable PDF exposure `dtFast < dtSlow` over `1 <= nFrames` frames strictly cuts total experiment time `nFrames * dtFast < nFrames * dtSlow` by exact saving `nFrames * (dtSlow - dtFast)`.
2. Zero-axiom `[]` `(20 * 4 + 20 * 12 = 20 * 16)` local-structure time-resolution kernel.
-/

theorem loc_struct_tr (nFrames dtFast dtSlow : Nat) (hN : 1 ≤ nFrames) (hD : dtFast < dtSlow) :
    nFrames * dtFast < nFrames * dtSlow ∧
    nFrames * dtFast + nFrames * (dtSlow - dtFast) = nFrames * dtSlow := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hD (by omega), ?_⟩
  have h1 : dtFast + (dtSlow - dtFast) = dtSlow := by omega
  calc nFrames * dtFast + nFrames * (dtSlow - dtFast)
      = nFrames * (dtFast + (dtSlow - dtFast)) := (Nat.mul_add nFrames dtFast (dtSlow - dtFast)).symm
    _ = nFrames * dtSlow := by rw [h1]

theorem loc_struct_tr_kernel :
    20 * 4 < 20 * 16 ∧ 20 * 4 + 20 * (16 - 4) = 20 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms loc_struct_tr
#print axioms loc_struct_tr_kernel
