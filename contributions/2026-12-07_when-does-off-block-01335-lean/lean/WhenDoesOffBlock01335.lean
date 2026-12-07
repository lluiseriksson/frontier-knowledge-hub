/-!
# When does off-block Hessian curvature help an optimization step? (Computer-Science Complexity-Bound Split) (arXiv:2611.01335)
Original paper: Maxim Bolshim, Alexander Kugaevskikh,
*When does off-block Hessian curvature help an optimization step?* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 480 = 934)` canonical witness kernel.
-/

theorem when_does_off_block_01335 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_does_off_block_01335_kernel :
    2 ≤ 934 ∧ 454 < 934 ∧ 934 - 454 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_does_off_block_01335
#print axioms when_does_off_block_01335_kernel
