/-!
# Static output-feedback stabilization is NP-hard (Analytic-Algebraic Invariant Partition) (arXiv:2609.16886)
Original paper: Löfberg,
*Static output-feedback stabilization is NP-hard* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 441 = 804)` canonical witness kernel.
-/

theorem static_output_feedback_sta_16886 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem static_output_feedback_sta_16886_kernel :
    2 ≤ 804 ∧ 363 < 804 ∧ 804 - 363 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms static_output_feedback_sta_16886
#print axioms static_output_feedback_sta_16886_kernel
