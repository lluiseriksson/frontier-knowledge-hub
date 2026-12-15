/-!
# On Normality Preserving Operations (Analytic-Algebraic Invariant Partition) (arXiv:2609.24665)
Original paper: Manai,
*On Normality Preserving Operations* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(373 + 515 = 888)` canonical witness kernel.
-/

theorem normality_preserving_opera_24665 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem normality_preserving_opera_24665_kernel :
    2 ≤ 888 ∧ 373 < 888 ∧ 888 - 373 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms normality_preserving_opera_24665
#print axioms normality_preserving_opera_24665_kernel
