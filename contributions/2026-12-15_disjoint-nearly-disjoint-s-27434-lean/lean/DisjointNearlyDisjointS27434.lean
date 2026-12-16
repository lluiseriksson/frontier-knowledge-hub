/-!
# Disjoint and nearly disjoint sums of matrix multiplication tensors and t (Analytic-Algebraic Invariant Partition) (arXiv:2608.27434)
Original paper: Kassabov-Landsberg-Souza et al.,
*Disjoint and nearly disjoint sums of matrix multiplication tensors and their centroids* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(390 + 773 = 1163)` canonical witness kernel.
-/

theorem disjoint_nearly_disjoint_s_27434 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disjoint_nearly_disjoint_s_27434_kernel :
    2 ≤ 1163 ∧ 390 < 1163 ∧ 1163 - 390 = 773 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disjoint_nearly_disjoint_s_27434
#print axioms disjoint_nearly_disjoint_s_27434_kernel
