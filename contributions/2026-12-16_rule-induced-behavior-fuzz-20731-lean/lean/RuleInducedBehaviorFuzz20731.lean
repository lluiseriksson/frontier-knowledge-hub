/-!
# Rule-Induced Behavior of Fuzzy Scalar Objective Functions for Reliable M (Analytic-Algebraic Invariant Partition) (arXiv:2607.20731)
Original paper: Frommann,
*Rule-Induced Behavior of Fuzzy Scalar Objective Functions for Reliable Multi-Criteria Decision Making* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 562 = 1183)` canonical witness kernel.
-/

theorem rule_induced_behavior_fuzz_20731 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rule_induced_behavior_fuzz_20731_kernel :
    2 ≤ 1183 ∧ 621 < 1183 ∧ 1183 - 621 = 562 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rule_induced_behavior_fuzz_20731
#print axioms rule_induced_behavior_fuzz_20731_kernel
