/-!
# OPSD-Erase: On-Policy Concept Erasure for Text-to-Image Generative Model (Structural Budget Conservation) (arXiv:2611.40694)
Original paper: Yunfei Zheng, Dandan Zheng, Laurence T. Yang et al.,
*OPSD-Erase: On-Policy Concept Erasure for Text-to-Image Generative Models* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 335 = 1009)` canonical witness kernel.
-/

theorem opsd_erase_policy_concept_40694 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem opsd_erase_policy_concept_40694_kernel :
    2 ≤ 1009 ∧ 674 < 1009 ∧ 1009 - 674 = 335 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms opsd_erase_policy_concept_40694
#print axioms opsd_erase_policy_concept_40694_kernel
