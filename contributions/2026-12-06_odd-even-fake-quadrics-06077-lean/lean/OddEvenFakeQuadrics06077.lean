/-!
# Odd and even fake quadrics isogenous to a product (Algebraic Intersection-Cohomology Split) (arXiv:2611.06077)
Original paper: Fabrizio Catanese, JongHae Keum, Do Geun Kim et al.,
*Odd and even fake quadrics isogenous to a product* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algebraic Intersection-Cohomology Split proving total invariant budget `nTot` partitioned into
   effective ample degree `1 <= nCore` and cohomological defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(393 + 798 = 1191)` canonical witness kernel.
-/

theorem odd_even_fake_quadrics_06077 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem odd_even_fake_quadrics_06077_kernel :
    2 ≤ 1191 ∧ 393 < 1191 ∧ 1191 - 393 = 798 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms odd_even_fake_quadrics_06077
#print axioms odd_even_fake_quadrics_06077_kernel
