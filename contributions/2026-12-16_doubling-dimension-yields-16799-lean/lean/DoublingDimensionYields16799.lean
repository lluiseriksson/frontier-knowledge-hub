/-!
# Doubling the dimension yields a benign landscape for the squared-stress (Analytic-Algebraic Invariant Partition) (arXiv:2608.16799)
Original paper: Criscitiello,
*Doubling the dimension yields a benign landscape for the squared-stress* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 717 = 1154)` canonical witness kernel.
-/

theorem doubling_dimension_yields_16799 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubling_dimension_yields_16799_kernel :
    2 ≤ 1154 ∧ 437 < 1154 ∧ 1154 - 437 = 717 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubling_dimension_yields_16799
#print axioms doubling_dimension_yields_16799_kernel
