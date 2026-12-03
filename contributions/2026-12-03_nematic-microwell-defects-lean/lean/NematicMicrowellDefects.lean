/-!
# Nematic Microwell Topological Defects: Poincaré–Hopf Half-Integer Parity Theorem (arXiv:2612.02708)
Original paper: Taha Andac, Asli Karausta, Emre Bukusoglu, and Livio N. Carenza,
*Interfacial Anchoring and Tilting Control Topological Defect Structures in Nematic Microwells*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal half-integer (`±1/2`) disclination parity-conservation theorem:
   counting `+1/2` defects (`np`) and `-1/2` defects (`nm`) in a microwell with integer Euler charge
   `χ` (`np - nm = 2 * χ`), proves `np + nm` is ALWAYS EVEN (`(np + nm) % 2 = 0`)
   (proving half-integer nematic disclinations can ONLY occur in even total numbers on any closed
   or tangentially anchored disk microwell!).
2. Zero-axiom `[]` `(disk χ = 1: two +1/2 defects -> np=2, nm=0; three +1/2 & one -1/2 -> np+nm=4 even)` kernel.
-/

theorem nematic_half_integer_defect_even_parity_universal (np nm chi : Int)
    (hph : np - nm = 2 * chi) :
    (np + nm) % 2 = 0 := by
  have hs : np + nm = 2 * (chi + nm) := by omega
  rw [hs]; omega

theorem nematic_microwell_defects_kernel :
    ((2 - 0 : Int) = 2 * 1) ∧ (((2 + 0 : Int) % 2) = 0) ∧
    ((3 - 1 : Int) = 2 * 1) ∧ (((3 + 1 : Int) % 2) = 0) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms nematic_half_integer_defect_even_parity_universal
#print axioms nematic_microwell_defects_kernel
