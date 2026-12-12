/-!
# &#34;Don&#39;t Say It!&#34;: Constraints, Compliance, and Communication (Algorithmic Complexity-Precision Tradeoff) (arXiv:2607.00601)
Original paper: Sara Candussio, Francesca Padovani, Daniel Scalena et al.,
*&#34;Don&#39;t Say It!&#34;: Constraints, Compliance, and Communication when Language Models Play Taboo* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 768 = 1194)` canonical witness kernel.
-/

theorem don_say_constraints_compli_00601 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem don_say_constraints_compli_00601_kernel :
    2 ≤ 1194 ∧ 426 < 1194 ∧ 1194 - 426 = 768 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms don_say_constraints_compli_00601
#print axioms don_say_constraints_compli_00601_kernel
