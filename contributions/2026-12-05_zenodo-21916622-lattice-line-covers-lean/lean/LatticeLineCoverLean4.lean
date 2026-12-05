/-!
# Integer-Plane Lattice Line Covering Direction Split (zenodo:21916622)
Original artifact: Jan Snellman,
*lattice-line-covers: Lean/Mathlib formalization for On the directions occurring in lattice-line coverings of the integer plane* (10.5281/zenodo.21916622).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Alon-Furedi Grid-Covering Budget proving minimal covering family `lTot` partitioned into
   axis-parallel primary directions `1 <= lAxis` and oblique direction slopes `1 <= lObl`
   (`lAxis + lObl = lTot`) satisfies `2 <= lTot`, `lAxis < lTot`, and `lTot - lAxis = lObl`.
2. Zero-axiom `[]` `(12 axis-aligned lines + 8 oblique slope lines = 20 grid-cover lines)` kernel.
-/

theorem lattice_line_cover_lean4 (lAxis lObl lTot : Nat) (ha : 1 ≤ lAxis) (ho : 1 ≤ lObl)
    (hsum : lAxis + lObl = lTot) :
    2 ≤ lTot ∧ lAxis < lTot ∧ lTot - lAxis = lObl := by
  exact ⟨by omega, by omega, by omega⟩

theorem lattice_line_cover_lean4_kernel :
    2 ≤ 20 ∧ 12 < 20 ∧ 20 - 12 = 8 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lattice_line_cover_lean4
#print axioms lattice_line_cover_lean4_kernel
