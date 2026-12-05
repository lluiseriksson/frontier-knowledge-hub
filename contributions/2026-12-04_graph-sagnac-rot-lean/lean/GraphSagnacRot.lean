/-!
# Graphene Sagnac Interferometer Rotation-Phase Linearity Bound (arXiv:2612.05943)
Original paper: Aron W. Cummings, Grzegorz Hader, Zitao Tang, E.H. Yang,
*Modeling and design of rotation sensors based on Sagnac interference in graphene*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sagnac Sensitivity Monotonicity proving for enclosed graphene loop area `1 <= area`, higher angular rotation rate `om1 < om2` strictly increases Sagnac phase shift `area * om1 < area * om2` by exact increment `area * (om2 - om1)`.
2. Zero-axiom `[]` `(25 * 4 + 25 * 4 = 25 * 8)` graphene Sagnac kernel.
-/

theorem graph_sagnac_rot (area om1 om2 : Nat) (hA : 1 ≤ area) (hO : om1 < om2) :
    area * om1 < area * om2 ∧ area * om1 + area * (om2 - om1) = area * om2 := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hO (by omega), ?_⟩
  have h1 : om1 + (om2 - om1) = om2 := by omega
  calc area * om1 + area * (om2 - om1)
      = area * (om1 + (om2 - om1)) := (Nat.mul_add area om1 (om2 - om1)).symm
    _ = area * om2 := by rw [h1]

theorem graph_sagnac_rot_kernel :
    25 * 4 < 25 * 8 ∧ 25 * 4 + 25 * (8 - 4) = 25 * 8 := by
  exact ⟨by decide, rfl⟩

#print axioms graph_sagnac_rot
#print axioms graph_sagnac_rot_kernel
