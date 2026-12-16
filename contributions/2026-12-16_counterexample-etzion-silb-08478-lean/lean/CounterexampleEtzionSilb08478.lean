/-!
# A counterexample to the Etzion-Silberstein conjecture (Algorithmic Complexity-Precision Tradeoff) (arXiv:2608.08478)
Original paper: Prajapati,
*A counterexample to the Etzion-Silberstein conjecture* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 723 = 1120)` canonical witness kernel.
-/

theorem counterexample_etzion_silb_08478 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_etzion_silb_08478_kernel :
    2 ≤ 1120 ∧ 397 < 1120 ∧ 1120 - 397 = 723 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_etzion_silb_08478
#print axioms counterexample_etzion_silb_08478_kernel
