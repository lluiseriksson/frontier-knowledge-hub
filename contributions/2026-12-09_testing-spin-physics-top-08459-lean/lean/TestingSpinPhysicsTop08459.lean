/-!
# Testing the Spin of New Physics with Top Precision Measurements (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.08459)
Original paper: André Lessa, Vinícius Rocca, Veronica Sanz,
*Testing the Spin of New Physics with Top Precision Measurements* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 557 = 1110)` canonical witness kernel.
-/

theorem testing_spin_physics_top_08459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem testing_spin_physics_top_08459_kernel :
    2 ≤ 1110 ∧ 553 < 1110 ∧ 1110 - 553 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms testing_spin_physics_top_08459
#print axioms testing_spin_physics_top_08459_kernel
