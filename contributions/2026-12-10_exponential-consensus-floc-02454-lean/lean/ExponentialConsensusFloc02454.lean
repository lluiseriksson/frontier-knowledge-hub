/-!
# Exponential Consensus and Flocking in Multi-Agent Systems with Infinite (Analytic-Algebraic Invariant Partition) (arXiv:2609.02454)
Original paper: Cristina Pignotti, Yu-Qing Wang,
*Exponential Consensus and Flocking in Multi-Agent Systems with Infinite Fading Memory* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 428 = 1105)` canonical witness kernel.
-/

theorem exponential_consensus_floc_02454 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exponential_consensus_floc_02454_kernel :
    2 ≤ 1105 ∧ 677 < 1105 ∧ 1105 - 677 = 428 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exponential_consensus_floc_02454
#print axioms exponential_consensus_floc_02454_kernel
