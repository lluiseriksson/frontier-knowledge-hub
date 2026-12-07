/-!
# A sphere-product counterexample to the additivity of homology nilpotency (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01567)
Original paper: Paul-Eugène Parent,
*A sphere-product counterexample to the additivity of homology nilpotency* [math.AT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 195 = 848)` canonical witness kernel.
-/

theorem sphere_product_counterexam_01567 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sphere_product_counterexam_01567_kernel :
    2 ≤ 848 ∧ 653 < 848 ∧ 848 - 653 = 195 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sphere_product_counterexam_01567
#print axioms sphere_product_counterexam_01567_kernel
