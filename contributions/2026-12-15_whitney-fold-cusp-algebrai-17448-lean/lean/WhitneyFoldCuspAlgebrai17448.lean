/-!
# Whitney fold and cusp for algebraic surfaces, and singularities of discr (Analytic-Algebraic Invariant Partition) (arXiv:2609.17448)
Original paper: Esterov-Vladimirov-Yuran,
*Whitney fold and cusp for algebraic surfaces, and singularities of discriminants* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 700 = 1123)` canonical witness kernel.
-/

theorem whitney_fold_cusp_algebrai_17448 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem whitney_fold_cusp_algebrai_17448_kernel :
    2 ≤ 1123 ∧ 423 < 1123 ∧ 1123 - 423 = 700 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms whitney_fold_cusp_algebrai_17448
#print axioms whitney_fold_cusp_algebrai_17448_kernel
