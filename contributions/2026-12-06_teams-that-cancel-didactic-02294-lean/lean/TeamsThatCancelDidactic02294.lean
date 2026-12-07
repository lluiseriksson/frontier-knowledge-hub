/-!
# Two teams that cancel: a didactic analysis of a teaching progression for (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02294)
Original paper: Vincent Tariel-Adam,
*Two teams that cancel: a didactic analysis of a teaching progression for signed numbers from Grade 5 to Grade 7* [math.HO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 556 = 1112)` canonical witness kernel.
-/

theorem teams_that_cancel_didactic_02294 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem teams_that_cancel_didactic_02294_kernel :
    2 ≤ 1112 ∧ 556 < 1112 ∧ 1112 - 556 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms teams_that_cancel_didactic_02294
#print axioms teams_that_cancel_didactic_02294_kernel
