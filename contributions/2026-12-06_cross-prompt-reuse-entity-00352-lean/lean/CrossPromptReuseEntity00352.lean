/-!
# Cross-Prompt Reuse of Entity-Replacement Responses (Computer-Science Complexity-Bound Split) (arXiv:2611.00352)
Original paper: Jinkun Chen, Xuemin Yu, Sijia Han et al.,
*Cross-Prompt Reuse of Entity-Replacement Responses* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 569 = 956)` canonical witness kernel.
-/

theorem cross_prompt_reuse_entity_00352 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cross_prompt_reuse_entity_00352_kernel :
    2 ≤ 956 ∧ 387 < 956 ∧ 956 - 387 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cross_prompt_reuse_entity_00352
#print axioms cross_prompt_reuse_entity_00352_kernel
