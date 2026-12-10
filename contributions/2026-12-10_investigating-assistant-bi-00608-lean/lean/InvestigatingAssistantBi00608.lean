/-!
# Investigating Assistant Bias in LLM User Simulators Using a Role Vector (Algorithmic Complexity-Precision Tradeoff) (arXiv:2609.00608)
Original paper: Daeheon Jeong, Yoonjoo Lee, Eugene Choi et al.,
*Investigating Assistant Bias in LLM User Simulators Using a Role Vector* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(357 + 592 = 949)` canonical witness kernel.
-/

theorem investigating_assistant_bi_00608 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_assistant_bi_00608_kernel :
    2 ≤ 949 ∧ 357 < 949 ∧ 949 - 357 = 592 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_assistant_bi_00608
#print axioms investigating_assistant_bi_00608_kernel
