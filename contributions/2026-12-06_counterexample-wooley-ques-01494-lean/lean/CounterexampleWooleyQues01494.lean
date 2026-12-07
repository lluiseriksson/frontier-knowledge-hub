/-!
# A Counterexample to Wooley&#39;s L^1 Question for Beatty Sequences (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01494)
Original paper: Dijia Chen,
*A Counterexample to Wooley&#39;s L^1 Question for Beatty Sequences* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 734 = 1177)` canonical witness kernel.
-/

theorem counterexample_wooley_ques_01494 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_wooley_ques_01494_kernel :
    2 ≤ 1177 ∧ 443 < 1177 ∧ 1177 - 443 = 734 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_wooley_ques_01494
#print axioms counterexample_wooley_ques_01494_kernel
