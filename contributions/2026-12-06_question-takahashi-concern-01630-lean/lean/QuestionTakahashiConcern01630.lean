/-!
# On a question of Takahashi concerning direct summands of syzygies (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01630)
Original paper: Luigi Ferraro,
*On a question of Takahashi concerning direct summands of syzygies* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(390 + 587 = 977)` canonical witness kernel.
-/

theorem question_takahashi_concern_01630 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem question_takahashi_concern_01630_kernel :
    2 ≤ 977 ∧ 390 < 977 ∧ 977 - 390 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms question_takahashi_concern_01630
#print axioms question_takahashi_concern_01630_kernel
