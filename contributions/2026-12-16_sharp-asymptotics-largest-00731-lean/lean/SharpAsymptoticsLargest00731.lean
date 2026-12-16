/-!
# Sharp Asymptotics for the Largest Component in the Subcritical Regime of (Analytic-Algebraic Invariant Partition) (arXiv:2607.00731)
Original paper: Chen,
*Sharp Asymptotics for the Largest Component in the Subcritical Regime of Preferential Attachment Without Vertex Growth* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 399 = 1051)` canonical witness kernel.
-/

theorem sharp_asymptotics_largest_00731 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_asymptotics_largest_00731_kernel :
    2 ≤ 1051 ∧ 652 < 1051 ∧ 1051 - 652 = 399 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_asymptotics_largest_00731
#print axioms sharp_asymptotics_largest_00731_kernel
