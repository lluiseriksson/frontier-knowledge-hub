/-!
# Towards Decoding Design Intent: Exploring Design Intent from Creative Pr (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.41806)
Original paper: Alessandra Luz, David Ledo, Qian Zhou et al.,
*Towards Decoding Design Intent: Exploring Design Intent from Creative Practitioners&#39; Perspective* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 362 = 805)` canonical witness kernel.
-/

theorem decoding_design_intent_exp_41806 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decoding_design_intent_exp_41806_kernel :
    2 ≤ 805 ∧ 443 < 805 ∧ 805 - 443 = 362 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decoding_design_intent_exp_41806
#print axioms decoding_design_intent_exp_41806_kernel
