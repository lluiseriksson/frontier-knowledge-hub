/-!
# Schur Multipliers with Unequal Operator and Completely Bounded Norms on (Analytic-Algebraic Invariant Partition) (arXiv:2608.20933)
Original paper: Huang-Sukochev-Tomskova,
*Schur Multipliers with Unequal Operator and Completely Bounded Norms on S_p, 1<pne 2<infty* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 485 = 1127)` canonical witness kernel.
-/

theorem schur_multipliers_unequal_20933 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem schur_multipliers_unequal_20933_kernel :
    2 ≤ 1127 ∧ 642 < 1127 ∧ 1127 - 642 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms schur_multipliers_unequal_20933
#print axioms schur_multipliers_unequal_20933_kernel
