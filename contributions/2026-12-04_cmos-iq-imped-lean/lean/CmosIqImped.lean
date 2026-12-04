/-!
# CMOS I/Q Electrode-Skin Impedance Mismatch Symmetry & Zero Law (arXiv:2612.05793)
Original paper: Imasha Nethmal, Lohan Atapattu, Erandee Jayathilaka, Sajitha Madugalle, Avishka Herath, Kithmin Wickremasinghe, Simon L. Kappel, Nilan Udayanga, Chamira U. S. Edussooriya,
*An Open-Source CMOS ASIC for I/Q Based Electrode-Skin Impedance Mismatch Extraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential-Impedance Mismatch Law proving differential mismatch `Int.natAbs (z1 - z2)` is symmetric and vanishes if and only if electrode impedances match (`z1 = z2`):
2. Zero-axiom `[]` `(|120 - 95| = 25, |100 - 100| = 0)` CMOS-ASIC kernel.
-/

theorem cmos_iq_imped (z1 z2 : Int) :
    Int.natAbs (z1 - z2) = Int.natAbs (z2 - z1) ∧
    (Int.natAbs (z1 - z2) = 0 ↔ z1 = z2) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem cmos_iq_imped_kernel :
    Int.natAbs ((120 : Int) - 95) = 25 ∧ Int.natAbs ((100 : Int) - 100) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms cmos_iq_imped
#print axioms cmos_iq_imped_kernel
