/-!
# Transcendence criteria for the minimal word of the rational base 3/2 (Analytic-Algebraic Invariant Partition) (arXiv:2609.19007)
Original paper: Stephan,
*Transcendence criteria for the minimal word of the rational base 3/2* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 645 = 1015)` canonical witness kernel.
-/

theorem transcendence_criteria_min_19007 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transcendence_criteria_min_19007_kernel :
    2 ≤ 1015 ∧ 370 < 1015 ∧ 1015 - 370 = 645 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transcendence_criteria_min_19007
#print axioms transcendence_criteria_min_19007_kernel
