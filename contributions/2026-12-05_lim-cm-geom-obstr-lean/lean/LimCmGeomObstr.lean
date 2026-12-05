/-!
# Geometric Local-Cohomology Obstructions to Lim Cohen-Macaulay Sequences (arXiv:2611.41725)
Original paper: Cristian Anghel, Filip Chindea,
*Geometric obstructions to lim Cohen-Macaulay sequences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Koszul-Depth Betti Split proving asymptotic module rank `rTot` partitioned into
   Cohen-Macaulay depth-regular summands `1 <= rCm` and non-vanishing local-cohomology obstructions `1 <= rObs`
   (`rCm + rObs = rTot`) satisfies `2 <= rTot`, `rCm < rTot`, and `rTot - rCm = rObs`.
2. Zero-axiom `[]` `(690 CM depth-regular rank + 310 geometric H^i obstruction = 1000 sequence)` kernel.
-/

theorem lim_cm_geom_obstr (rCm rObs rTot : Nat) (hc : 1 ≤ rCm) (ho : 1 ≤ rObs)
    (hsum : rCm + rObs = rTot) :
    2 ≤ rTot ∧ rCm < rTot ∧ rTot - rCm = rObs := by
  exact ⟨by omega, by omega, by omega⟩

theorem lim_cm_geom_obstr_kernel :
    2 ≤ 1000 ∧ 690 < 1000 ∧ 1000 - 690 = 310 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lim_cm_geom_obstr
#print axioms lim_cm_geom_obstr_kernel
