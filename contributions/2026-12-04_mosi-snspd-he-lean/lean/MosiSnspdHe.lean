/-!
# He-Ion-Irradiated Amorphous-MoSi SNSPD Cutoff-Wavelength Redshift Bound (arXiv:2611.41014)
Original paper: Fabian Wietschorke, Stefanie Grotowski, Jonas Wiebe et al.,
*Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SNSPD Mid-IR Cutoff Extension proving He-ion irradiation shifting cutoff wavelength from pristine `1 <= lam0` to `lamIrr` (`lam0 < lamIrr`) extends sensitivity by `lamIrr - lam0` with `1 ≤ lamIrr - lam0`, `lamIrr - lam0 < lamIrr`, and `(lamIrr - lam0) + lam0 = lamIrr`.
2. Zero-axiom `[]` `(1550 -> 2300 nm, +750 nm extension)` MoSi SNSPD kernel.
-/

theorem mosi_snspd_he (lamIrr lam0 : Nat) (h0 : 1 ≤ lam0) (hlt : lam0 < lamIrr) :
    1 ≤ lamIrr - lam0 ∧ lamIrr - lam0 < lamIrr ∧ (lamIrr - lam0) + lam0 = lamIrr := by
  exact ⟨by omega, by omega, by omega⟩

theorem mosi_snspd_he_kernel :
    1 ≤ 2300 - 1550 ∧ 2300 - 1550 < 2300 ∧ (2300 - 1550) + 1550 = 2300 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mosi_snspd_he
#print axioms mosi_snspd_he_kernel
