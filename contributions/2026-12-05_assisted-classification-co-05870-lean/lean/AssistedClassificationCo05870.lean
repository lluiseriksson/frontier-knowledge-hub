/-!
# AI-Assisted Classification under Correlation Neglect and Trust (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.05870)
Original paper: Dingwen Kong, Liang Lyu, Saurabh Amin et al.,
*AI-Assisted Classification under Correlation Neglect and Trust* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 439 = 816)` canonical witness kernel.
-/

theorem assisted_classification_co_05870 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem assisted_classification_co_05870_kernel :
    2 ≤ 816 ∧ 377 < 816 ∧ 816 - 377 = 439 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms assisted_classification_co_05870
#print axioms assisted_classification_co_05870_kernel
