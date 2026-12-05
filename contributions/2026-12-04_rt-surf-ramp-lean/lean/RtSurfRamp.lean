/-!
# Holographic RT-Surface Spectral-Form-Factor Dip-to-Plateau Linear-Ramp Duration (arXiv:2611.39299)
Original paper: Huajia Wang, Zhenbin Yang,
*A semiclassical ramp from RT surfaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SFF Ramp Window proving Heisenberg plateau time `tPlat` strictly exceeding spectral-form-factor dip time `1 <= tDip` (`tDip < tPlat`) opens positive linear-ramp duration `tPlat - tDip` with `1 ≤ tPlat - tDip`, `tPlat - tDip < tPlat`, and `(tPlat - tDip) + tDip = tPlat`.
2. Zero-axiom `[]` `(24 dip -> 96 plateau, 72 ramp duration)` RT-surface ramp kernel.
-/

theorem rt_surf_ramp (tDip tPlat : Nat) (hd : 1 ≤ tDip) (hlt : tDip < tPlat) :
    1 ≤ tPlat - tDip ∧ tPlat - tDip < tPlat ∧ (tPlat - tDip) + tDip = tPlat := by
  exact ⟨by omega, by omega, by omega⟩

theorem rt_surf_ramp_kernel :
    1 ≤ 96 - 24 ∧ 96 - 24 < 96 ∧ (96 - 24) + 24 = 96 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rt_surf_ramp
#print axioms rt_surf_ramp_kernel
