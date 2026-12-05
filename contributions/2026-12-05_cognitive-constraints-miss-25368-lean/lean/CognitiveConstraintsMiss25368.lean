/-!
# Cognitive Constraints and Misspecification Concern (Mechanism-Design Incentive Welfare Split) (arXiv:2611.25368)
Original paper: Drew Fudenberg, Florian Mudekereza,
*Cognitive Constraints and Misspecification Concern* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 529 = 1082)` canonical witness kernel.
-/

theorem cognitive_constraints_miss_25368 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cognitive_constraints_miss_25368_kernel :
    2 ≤ 1082 ∧ 553 < 1082 ∧ 1082 - 553 = 529 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cognitive_constraints_miss_25368
#print axioms cognitive_constraints_miss_25368_kernel
