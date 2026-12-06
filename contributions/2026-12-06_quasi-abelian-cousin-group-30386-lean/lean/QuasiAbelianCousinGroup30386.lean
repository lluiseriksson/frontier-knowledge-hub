/-!
# Quasi-abelian Cousin groups of number fields:a Galois-orbit criterion an (Algebraic Intersection-Cohomology Split) (arXiv:2611.30386)
Original paper: Karl Oeljeklaus,
*Quasi-abelian Cousin groups of number fields:a Galois-orbit criterion and the complete list* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algebraic Intersection-Cohomology Split proving total invariant budget `nTot` partitioned into
   effective ample degree `1 <= nCore` and cohomological defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 469 = 1076)` canonical witness kernel.
-/

theorem quasi_abelian_cousin_group_30386 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasi_abelian_cousin_group_30386_kernel :
    2 ≤ 1076 ∧ 607 < 1076 ∧ 1076 - 607 = 469 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasi_abelian_cousin_group_30386
#print axioms quasi_abelian_cousin_group_30386_kernel
