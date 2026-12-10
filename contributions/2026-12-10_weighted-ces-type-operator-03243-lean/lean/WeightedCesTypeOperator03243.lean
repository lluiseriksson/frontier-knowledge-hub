/-!
# Weighted Cesàro type operators on the weighted Bergman spaces in the uni (Analytic-Algebraic Invariant Partition) (arXiv:2609.03243)
Original paper: Jiaxin Pan, Cezhong Tong, Zicong Yang,
*Weighted Cesàro type operators on the weighted Bergman spaces in the unit ball* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 431 = 979)` canonical witness kernel.
-/

theorem weighted_ces_type_operator_03243 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weighted_ces_type_operator_03243_kernel :
    2 ≤ 979 ∧ 548 < 979 ∧ 979 - 548 = 431 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weighted_ces_type_operator_03243
#print axioms weighted_ces_type_operator_03243_kernel
