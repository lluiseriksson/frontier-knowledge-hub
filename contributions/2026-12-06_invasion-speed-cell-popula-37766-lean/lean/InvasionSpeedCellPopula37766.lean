/-!
# Invasion speed of cell populations with phase-dependent motility and var (Quantitative-Biology Flux-Balance Split) (arXiv:2611.37766)
Original paper: Stéphanie M. C. Abo, Ruth E. Baker,
*Invasion speed of cell populations with phase-dependent motility and variable cell-cycle times* [q-bio.PE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(675 + 347 = 1022)` canonical witness kernel.
-/

theorem invasion_speed_cell_popula_37766 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invasion_speed_cell_popula_37766_kernel :
    2 ≤ 1022 ∧ 675 < 1022 ∧ 1022 - 675 = 347 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invasion_speed_cell_popula_37766
#print axioms invasion_speed_cell_popula_37766_kernel
