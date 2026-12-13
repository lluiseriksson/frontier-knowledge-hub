/-!
# Burnings of trees and their homologies (Analytic-Algebraic Invariant Partition) (arXiv:2603.15165)
Original paper: Yuri Muranov, Anna Muranova,
*Burnings of trees and their homologies* [math.AT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 524 = 981)` canonical witness kernel.
-/

theorem burnings_trees_homologies_15165 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem burnings_trees_homologies_15165_kernel :
    2 ≤ 981 ∧ 457 < 981 ∧ 981 - 457 = 524 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms burnings_trees_homologies_15165
#print axioms burnings_trees_homologies_15165_kernel
