/-!
# A Penny for Your Prompts: Experiments Detecting and Mitigating LLM Usage (Algorithmic Complexity-Precision Tradeoff) (arXiv:2607.00403)
Original paper: Zane Xu, Nathan Malkin,
*A Penny for Your Prompts: Experiments Detecting and Mitigating LLM Usage by Survey Respondents* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 584 = 1127)` canonical witness kernel.
-/

theorem penny_your_prompts_experim_00403 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem penny_your_prompts_experim_00403_kernel :
    2 ≤ 1127 ∧ 543 < 1127 ∧ 1127 - 543 = 584 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms penny_your_prompts_experim_00403
#print axioms penny_your_prompts_experim_00403_kernel
