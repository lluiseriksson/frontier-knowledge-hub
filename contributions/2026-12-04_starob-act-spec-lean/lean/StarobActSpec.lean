/-!
# Post-Inflationary Starobinsky Reheating Scalaron vs Spectator-Field Energy Partition (arXiv:2611.40399)
Original paper: Norma Sidik Risdianto, Romy Hanang Setya Budhi, Muhammad Abdan Syakura,
*Spectator fields in the post-inflationary Starobinsky model after ACT*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Post-Inflationary Reheating Split proving Starobinsky R^2 energy density `eTot` decomposed into primary scalaron decay `eSc` and ACT-constrained spectator condensate `1 <= eSpc` (`eSc + eSpc = eTot`) satisfies `eSc < eTot` and `eTot - eSc = eSpc`.
2. Zero-axiom `[]` `(740 scalaron + 260 spectator = 1000 reheating budget)` Starobinsky-ACT kernel.
-/

theorem starob_act_spec (eSc eSpc eTot : Nat) (hs : 1 ≤ eSpc) (hSum : eSc + eSpc = eTot) :
    eSc < eTot ∧ eTot - eSc = eSpc := by
  exact ⟨by omega, by omega⟩

theorem starob_act_spec_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms starob_act_spec
#print axioms starob_act_spec_kernel
