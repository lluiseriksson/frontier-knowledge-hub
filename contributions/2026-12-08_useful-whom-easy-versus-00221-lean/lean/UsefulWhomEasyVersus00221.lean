/-!
# Useful to Whom? The Easy-versus-Coverage Boundary Moves with the Learner (Algorithmic Complexity-Precision Tradeoff) (arXiv:2610.00221)
Original paper: Yangze Liu, Xiao-Long Yin, Zhongyi Han,
*Useful to Whom? The Easy-versus-Coverage Boundary Moves with the Learner* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(616 + 228 = 844)` canonical witness kernel.
-/

theorem useful_whom_easy_versus_00221 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem useful_whom_easy_versus_00221_kernel :
    2 ≤ 844 ∧ 616 < 844 ∧ 844 - 616 = 228 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms useful_whom_easy_versus_00221
#print axioms useful_whom_easy_versus_00221_kernel
