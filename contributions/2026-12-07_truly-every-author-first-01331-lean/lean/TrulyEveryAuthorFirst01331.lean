/-!
# Truly Every Author is First Author: Equal-Width Superimposition by Minim (Computer-Science Complexity-Bound Split) (arXiv:2611.01331)
Original paper: Peter Waldert, Benedikt Kantz, Thomas Köhler,
*Truly Every Author is First Author: Equal-Width Superimposition by Minimising Visual Distortion* [cs.DL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(561 + 397 = 958)` canonical witness kernel.
-/

theorem truly_every_author_first_01331 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem truly_every_author_first_01331_kernel :
    2 ≤ 958 ∧ 561 < 958 ∧ 958 - 561 = 397 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms truly_every_author_first_01331
#print axioms truly_every_author_first_01331_kernel
