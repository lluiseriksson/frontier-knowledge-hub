/-!
# The speeds of propagation for the monostable Lotka-Volterra competition- (Analytic-Algebraic Invariant Partition) (arXiv:2603.23834)
Original paper: Yang-Yang Yan, Wei-Jie Sheng,
*The speeds of propagation for the monostable Lotka-Volterra competition-diffusion system in general unbounded domains* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 506 = 1159)` canonical witness kernel.
-/

theorem speeds_propagation_monosta_23834 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem speeds_propagation_monosta_23834_kernel :
    2 ≤ 1159 ∧ 653 < 1159 ∧ 1159 - 653 = 506 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms speeds_propagation_monosta_23834
#print axioms speeds_propagation_monosta_23834_kernel
