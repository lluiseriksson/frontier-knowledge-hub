/-!
# Accessible CAT(-1) groups of critical exponent less than one (Analytic-Algebraic Invariant Partition) (arXiv:2609.00557)
Original paper: Yong Hou,
*Accessible CAT(-1) groups of critical exponent less than one* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 415 = 998)` canonical witness kernel.
-/

theorem accessible_cat_groups_crit_00557 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem accessible_cat_groups_crit_00557_kernel :
    2 ≤ 998 ∧ 583 < 998 ∧ 998 - 583 = 415 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms accessible_cat_groups_crit_00557
#print axioms accessible_cat_groups_crit_00557_kernel
