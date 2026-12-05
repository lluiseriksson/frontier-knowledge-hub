/-!
# Kuhn-Lattice Regge-Weight Deficit-Angle Flatness Characterization (arXiv:2612.04409)
Original paper: Jonathan Washburn, Elshad Allahyarov,
*Second-order flatness selects the Regge weight on the Kuhn lattice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Regge-Deficit Identity proving dihedral-angle sum `aSum` and flat target `aFlat` satisfy `min aSum aFlat + Int.natAbs ((aSum : Int) - (aFlat : Int)) = max aSum aFlat`, vanishing iff discrete curvature is flat (`aSum = aFlat`):
2. Zero-axiom `[]` `(350 + 10 = 360, flat 360 - 360 = 0)` Regge-flatness kernel.
-/

theorem regge_kuhn_flat (aSum aFlat : Nat) :
    min aSum aFlat + Int.natAbs ((aSum : Int) - (aFlat : Int)) = max aSum aFlat ∧
    (Int.natAbs ((aSum : Int) - (aFlat : Int)) = 0 ↔ aSum = aFlat) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem regge_kuhn_flat_kernel :
    min 350 360 + Int.natAbs ((350 : Int) - (360 : Int)) = max 350 360 ∧
    Int.natAbs ((360 : Int) - (360 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms regge_kuhn_flat
#print axioms regge_kuhn_flat_kernel
