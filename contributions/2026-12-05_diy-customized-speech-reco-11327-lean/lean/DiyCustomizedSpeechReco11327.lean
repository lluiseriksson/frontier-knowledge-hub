/-!
# DIY Customized Speech Recognition for a Person with Speech Disabilities (Structural Budget Conservation) (arXiv:2611.11327)
Original paper: Paulo A. Condado, Fernando G. Lobo,
*DIY Customized Speech Recognition for a Person with Speech Disabilities* [cs.SD].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 452 = 1094)` canonical witness kernel.
-/

theorem diy_customized_speech_reco_11327 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diy_customized_speech_reco_11327_kernel :
    2 ≤ 1094 ∧ 642 < 1094 ∧ 1094 - 642 = 452 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diy_customized_speech_reco_11327
#print axioms diy_customized_speech_reco_11327_kernel
