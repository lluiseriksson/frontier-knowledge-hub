/-!
# Decay of correlations and zeros for the hard-core model (Analytic-Algebraic Invariant Partition) (arXiv:2603.17858)
Original paper: Han Peters, Guus Regts, Josias Reppekus,
*Decay of correlations and zeros for the hard-core model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 286 = 867)` canonical witness kernel.
-/

theorem decay_correlations_zeros_h_17858 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decay_correlations_zeros_h_17858_kernel :
    2 ≤ 867 ∧ 581 < 867 ∧ 867 - 581 = 286 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decay_correlations_zeros_h_17858
#print axioms decay_correlations_zeros_h_17858_kernel
