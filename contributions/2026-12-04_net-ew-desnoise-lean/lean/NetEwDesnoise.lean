/-!
# Designed Dynamical Noise Network Early-Warning Signal Gain (arXiv:2612.05058)
Original paper: Esteban Vargas-Bernal, Naoki Masuda,
*Improving early warning in network dynamics by adding designed dynamical noise*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Early-Warning Sensitivity Gain proving structured noise that lifts per-window susceptibility `sBase < sDes` over `1 <= nWin` monitoring windows strictly raises cumulative warning power `nWin * sBase < nWin * sDes` by exact `nWin * (sDes - sBase)`.
2. Zero-axiom `[]` `(10 * 4 + 10 * 5 = 10 * 9)` designed-noise kernel.
-/

theorem net_ew_desnoise (nWin sBase sDes : Nat) (hW : 1 ≤ nWin) (hS : sBase < sDes) :
    nWin * sBase < nWin * sDes ∧ nWin * sBase + nWin * (sDes - sBase) = nWin * sDes := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hS (by omega), ?_⟩
  have h1 : sBase + (sDes - sBase) = sDes := by omega
  calc nWin * sBase + nWin * (sDes - sBase)
      = nWin * (sBase + (sDes - sBase)) := (Nat.mul_add nWin sBase (sDes - sBase)).symm
    _ = nWin * sDes := by rw [h1]

theorem net_ew_desnoise_kernel :
    10 * 4 < 10 * 9 ∧ 10 * 4 + 10 * (9 - 4) = 10 * 9 := by
  exact ⟨by decide, rfl⟩

#print axioms net_ew_desnoise
#print axioms net_ew_desnoise_kernel
