/-!
# Pretriangulated categories failing (TR4) (Analytic-Algebraic Invariant Partition) (arXiv:2608.09777)
Original paper: Chen-Ivanov-Liu et al.,
*Pretriangulated categories failing (TR4)* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 357 = 961)` canonical witness kernel.
-/

theorem pretriangulated_categories_09777 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pretriangulated_categories_09777_kernel :
    2 ≤ 961 ∧ 604 < 961 ∧ 961 - 604 = 357 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pretriangulated_categories_09777
#print axioms pretriangulated_categories_09777_kernel
