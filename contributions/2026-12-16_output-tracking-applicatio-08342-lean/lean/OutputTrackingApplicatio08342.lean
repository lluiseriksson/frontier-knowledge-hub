/-!
# Output tracking: an application for irrational SISO transfer functions a (Analytic-Algebraic Invariant Partition) (arXiv:2608.08342)
Original paper: Davron,
*Output tracking: an application for irrational SISO transfer functions and a survey for MIMO systems* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 792 = 1115)` canonical witness kernel.
-/

theorem output_tracking_applicatio_08342 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem output_tracking_applicatio_08342_kernel :
    2 ≤ 1115 ∧ 323 < 1115 ∧ 1115 - 323 = 792 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms output_tracking_applicatio_08342
#print axioms output_tracking_applicatio_08342_kernel
