/-!
# Metal-Poor `α`-Enhanced Protoplanetary Disks: `C/O < 1` Water-Reservoir Theorem (arXiv:2612.02665)
Original paper: Jéa Adams Redai, Jenny Calahan, Karin I. Öberg, Sean M. Andrews, Alice Booth, and William Balmer,
*Metal-Poor but Water-Rich: The Protoplanetary Disks of `α`-Enhanced Stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `CO`-lockup water-oxygen reservoir theorem:
   for carbon abundance `C` and oxygen abundance `O`, after `CO` consumes `C` atoms of oxygen,
   the available water-forming oxygen `O - C` is strictly positive (`0 < O - C`) IF AND ONLY IF
   `C < O` (`C/O < 1`), AND `α`-enhancement (`O ↦ O + dO`, `dO > 0`) strictly enlarges the water reservoir!
2. Zero-axiom `[]` `(C = 4, O = 10 -> C/O = 2/5 < 1, free O for H₂O = 6 > 0)` kernel.
-/

theorem protoplanetary_disk_co_water_reservoir_universal (C O dO : Nat) (hdO : 0 < dO) :
    (0 < O - C ↔ C < O) ∧ (C < O → O - C < (O + dO) - C) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun h => by omega⟩

theorem alpha_disk_water_kernel :
    (4 < 10) ∧ (10 - 4 = 6) ∧ (6 < (10 + 3) - 4) :=
  ⟨by decide, rfl, by decide⟩

#print axioms protoplanetary_disk_co_water_reservoir_universal
#print axioms alpha_disk_water_kernel
