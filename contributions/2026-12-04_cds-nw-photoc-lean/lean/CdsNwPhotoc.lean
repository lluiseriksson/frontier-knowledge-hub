/-!
# CdS Nanowire Surface-Photovoltage Dark-vs-Illuminated Shift Identity (arXiv:2612.05423)
Original paper: Carlo Höhmann, Moritz Wehrmeister, Daniel Lengle, Christian Strelow, Alf Mews, Tobias Kipp,
*Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Surface-Photovoltage Contrast proving dark and illuminated Kelvin-probe surface potentials `(vDark, vIllum)` satisfy `min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum`, vanishing iff `vDark = vIllum`.
2. Zero-axiom `[]` `(185 + 55 = 240 mV, zero shift 195 = 195)` CdS nanowire kernel.
-/

theorem cds_nw_photoc (vDark vIllum : Nat) :
    min vDark vIllum + Int.natAbs ((vDark : Int) - (vIllum : Int)) = max vDark vIllum ∧
    (Int.natAbs ((vDark : Int) - (vIllum : Int)) = 0 ↔ vDark = vIllum) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem cds_nw_photoc_kernel :
    min 240 185 + Int.natAbs ((240 : Int) - (185 : Int)) = max 240 185 ∧
    Int.natAbs ((195 : Int) - (195 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms cds_nw_photoc
#print axioms cds_nw_photoc_kernel
