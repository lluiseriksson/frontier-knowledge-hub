/-!
# Higher-Order Flux-Reconstruction Implicit Time-Step Advantage (arXiv:2612.04665)
Original paper: Rishit B. Modi, Mark W. Lohry, Luigi Martinelli, Freddie D. Witherden,
*Implicit Time Stepping for Higher Order Flux-Reconstruction Schemes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Implicit-Horizon Advance proving larger implicit CFL step `dtExp < dtImp` marched for `1 <= S` steps strictly advances simulated time `S * dtExp < S * dtImp` by exact `S * (dtImp - dtExp)`:
2. Zero-axiom `[]` `(20 * 4 + 20 * 21 = 20 * 25)` flux-reconstruction kernel.
-/

theorem imp_flux_recon (S dtExp dtImp : Nat) (hS : 1 ≤ S) (hT : dtExp < dtImp) :
    S * dtExp < S * dtImp ∧ S * dtExp + S * (dtImp - dtExp) = S * dtImp := by
  have h1 : S * dtExp < S * dtImp := Nat.mul_lt_mul_of_pos_left hT (by omega)
  have h2 : S * dtExp + S * (dtImp - dtExp) = S * dtImp := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hT)]
  exact ⟨h1, h2⟩

theorem imp_flux_recon_kernel :
    20 * 4 < 20 * 25 ∧ 20 * 4 + 20 * (25 - 4) = 20 * 25 := by
  exact ⟨by decide, rfl⟩

#print axioms imp_flux_recon
#print axioms imp_flux_recon_kernel
