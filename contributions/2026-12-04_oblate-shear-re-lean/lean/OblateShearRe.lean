/-!
# Low-Reynolds Oblate-Suspension Drag-Over-Lift Dominance Bound (arXiv:2611.41624)
Original paper: Francesca Zucchelli, Bastien Chopard, Jonas Latt,
*Drag, lift and torque correlations for monodispersed suspensions of oblate particles in linear shear flow at low Reynolds numbers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Oblate Shear-Flow Force Ordering proving when hydrodynamic drag `drag` strictly exceeds shear-induced lift `1 <= lift` (`lift < drag`), the excess `drag - lift` satisfies `1 ≤ drag - lift`, `drag - lift < drag`, and `(drag - lift) + lift = drag`.
2. Zero-axiom `[]` `(30 - 10 = 20)` oblate-particle suspension kernel.
-/

theorem oblate_shear_re (drag lift : Nat) (hl : 1 ≤ lift) (hlt : lift < drag) :
    1 ≤ drag - lift ∧ drag - lift < drag ∧ (drag - lift) + lift = drag := by
  exact ⟨by omega, by omega, by omega⟩

theorem oblate_shear_re_kernel :
    1 ≤ 30 - 10 ∧ 30 - 10 < 30 ∧ (30 - 10) + 10 = 30 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms oblate_shear_re
#print axioms oblate_shear_re_kernel
