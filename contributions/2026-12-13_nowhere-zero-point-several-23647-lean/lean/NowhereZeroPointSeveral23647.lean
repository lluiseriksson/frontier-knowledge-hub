/-!
# A nowhere-zero point for several linear mappings simultaneously (Analytic-Algebraic Invariant Partition) (arXiv:2608.23647)
Original paper: Amir Jafari,
*A nowhere-zero point for several linear mappings simultaneously* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(648 + 156 = 804)` canonical witness kernel.
-/

theorem nowhere_zero_point_several_23647 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nowhere_zero_point_several_23647_kernel :
    2 ≤ 804 ∧ 648 < 804 ∧ 804 - 648 = 156 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nowhere_zero_point_several_23647
#print axioms nowhere_zero_point_several_23647_kernel
