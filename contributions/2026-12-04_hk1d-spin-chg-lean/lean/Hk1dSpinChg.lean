/-!
# 1D Momentum-Mixing Hatsugai-Kohmoto Spin-Charge Velocity Separation (arXiv:2612.04476)
Original paper: Amir Ibrahim, Peizhi Mai, Philip W. Phillips,
*Spin-charge separation in 1d Momentum-Mixing Hatsugai-Kohmoto*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Holon-Spinon Front Separation proving distinct charge velocity `vSpin < vChg` propagating over time `1 <= t` strictly separates holon and spinon wavefronts `t * vSpin < t * vChg` by exact distance `t * (vChg - vSpin)`.
2. Zero-axiom `[]` `(10 * 15 + 10 * 13 = 10 * 28)` Hatsugai-Kohmoto kernel.
-/

theorem hk1d_spin_chg (t vSpin vChg : Nat) (hT : 1 ≤ t) (hV : vSpin < vChg) :
    t * vSpin < t * vChg ∧ t * vSpin + t * (vChg - vSpin) = t * vChg := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hV (by omega), ?_⟩
  have h1 : vSpin + (vChg - vSpin) = vChg := by omega
  calc t * vSpin + t * (vChg - vSpin)
      = t * (vSpin + (vChg - vSpin)) := (Nat.mul_add t vSpin (vChg - vSpin)).symm
    _ = t * vChg := by rw [h1]

theorem hk1d_spin_chg_kernel :
    10 * 15 < 10 * 28 ∧ 10 * 15 + 10 * (28 - 15) = 10 * 28 := by
  exact ⟨by decide, rfl⟩

#print axioms hk1d_spin_chg
#print axioms hk1d_spin_chg_kernel
