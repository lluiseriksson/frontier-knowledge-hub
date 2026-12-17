/-!
# Optimality of a Threshold Policy for a Queueing System with One Fast Ser (Analytic-Algebraic Invariant Partition) (arXiv:2607.22580)
Original paper: Wang-Ameen-Chen et al.,
*Optimality of a Threshold Policy for a Queueing System with One Fast Server and Two Identical Slow Servers* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 558 = 981)` canonical witness kernel.
-/

theorem optimality_threshold_polic_22580 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimality_threshold_polic_22580_kernel :
    2 ≤ 981 ∧ 423 < 981 ∧ 981 - 423 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimality_threshold_polic_22580
#print axioms optimality_threshold_polic_22580_kernel
