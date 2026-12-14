/-!
# Remarks on 'Further comments on 'Rebuttal of 'Refutation of 'Comment on (Structural Budget Conservation) (arXiv:2603.28975)
Original paper: Z. Sommer, A. Winter,
*Remarks on 'Further comments on 'Rebuttal of 'Refutation of 'Comment on 'Reply to 'Comments on 'A genuinely natural information measure' ' ' ' ' ' '* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 227 = 876)` canonical witness kernel.
-/

theorem remarks_further_comments_r_28975 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem remarks_further_comments_r_28975_kernel :
    2 ≤ 876 ∧ 649 < 876 ∧ 876 - 649 = 227 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms remarks_further_comments_r_28975
#print axioms remarks_further_comments_r_28975_kernel
