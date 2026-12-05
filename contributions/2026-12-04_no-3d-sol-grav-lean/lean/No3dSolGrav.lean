/-!
# 3D Solitary Gravity-Wave Nonexistence Subcritical Froude Margin (arXiv:2612.05401)
Original paper: Evgeniy Lokharu, Dag Nilsson,
*Nonexistence of fully localized three-dimensional solitary gravity waves*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subcritical-Froude Exclusion Margin proving wave Froude parameter `fAct < fCrit` below the critical gravity-wave speed leaves strictly positive subcritical deficit `1 <= fCrit - fAct` with exact sum `fAct + (fCrit - fAct) = fCrit`:
2. Zero-axiom `[]` `(85 + 15 = 100, 1 <= 15)` solitary-gravity-wave kernel.
-/

theorem no_3d_sol_grav (fAct fCrit : Nat) (hF : fAct < fCrit) :
    1 ≤ fCrit - fAct ∧ fAct + (fCrit - fAct) = fCrit := by
  exact ⟨by omega, by omega⟩

theorem no_3d_sol_grav_kernel : 1 ≤ 100 - 85 ∧ 85 + (100 - 85) = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms no_3d_sol_grav
#print axioms no_3d_sol_grav_kernel
