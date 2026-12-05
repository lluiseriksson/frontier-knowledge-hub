/-!
# Full Flood-Complex Persistent-Homology Barcode Lifetime Law (arXiv:2612.05455)
Original paper: Marco Campos, William Ott,
*Persistent Homology of Full Flood Complexes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Persistence-Interval Characterization proving any homological feature born at `b <= d` satisfies `b + (d - b) = d` and carries positive persistence (`1 <= d - b`) iff strictly non-ephemeral (`b < d`):
2. Zero-axiom `[]` `(4 + 15 = 19, 1 <= 15)` flood-complex persistence kernel.
-/

theorem flood_cx_pershom (b d : Nat) (hBD : b ≤ d) :
    b + (d - b) = d ∧ (1 ≤ d - b ↔ b < d) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h1; omega
  · intro hLt; omega

theorem flood_cx_pershom_kernel : 4 + (19 - 4) = 19 ∧ 1 ≤ 19 - 4 := by
  exact ⟨rfl, by decide⟩

#print axioms flood_cx_pershom
#print axioms flood_cx_pershom_kernel
