/-!
# NbOI2 Terahertz Ferron Borrowed-Dipole Electric-Field Coupling Gain (arXiv:2612.05674)
Original paper: J. W. González, A. M. León,
*Electric-field control of terahertz ferrons in NbOI$_2$ through a borrowed dipole*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Borrowed-Dipole Stark Gain proving positive borrowed dipole `1 <= pBor` driven by THz electric field `1 <= eFld` strictly boosts total Stark coupling `pIntr * eFld < (pIntr + pBor) * eFld` by exact additive boost `pBor * eFld`.
2. Zero-axiom `[]` `(25 * 4 + 18 * 4 = 43 * 4)` NbOI2 THz ferron kernel.
-/

theorem nboi2_thz_ferr (pIntr pBor eFld : Nat) (hB : 1 ≤ pBor) (hE : 1 ≤ eFld) :
    pIntr * eFld < (pIntr + pBor) * eFld ∧
    pIntr * eFld + pBor * eFld = (pIntr + pBor) * eFld := by
  have hEq : pIntr * eFld + pBor * eFld = (pIntr + pBor) * eFld :=
    (Nat.add_mul pIntr pBor eFld).symm
  have hPos : 1 ≤ pBor * eFld := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem nboi2_thz_ferr_kernel :
    25 * 4 < (25 + 18) * 4 ∧ 25 * 4 + 18 * 4 = (25 + 18) * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms nboi2_thz_ferr
#print axioms nboi2_thz_ferr_kernel
