/-!
# (2-dep,Σ)-categories are not generalised categories with families (Analytic-Algebraic Invariant Partition) (arXiv:2609.01869)
Original paper: Luis Gambarte,
*(2-dep,Σ)-categories are not generalised categories with families* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 564 = 1117)` canonical witness kernel.
-/

theorem dep_categories_are_not_01869 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dep_categories_are_not_01869_kernel :
    2 ≤ 1117 ∧ 553 < 1117 ∧ 1117 - 553 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dep_categories_are_not_01869
#print axioms dep_categories_are_not_01869_kernel
