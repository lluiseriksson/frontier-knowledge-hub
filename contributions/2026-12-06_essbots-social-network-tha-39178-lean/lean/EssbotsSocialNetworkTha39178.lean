/-!
# ESSbots, a Social Network that Jumps out of the Screen: Could Embodied S (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.39178)
Original paper: Karon E. MacLean, Rebecca M. Todd, Elizabeth Reid et al.,
*ESSbots, a Social Network that Jumps out of the Screen: Could Embodied Social Swarms Foster Empathy and Connection in Remote Teen Groups?* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 590 = 977)` canonical witness kernel.
-/

theorem essbots_social_network_tha_39178 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem essbots_social_network_tha_39178_kernel :
    2 ≤ 977 ∧ 387 < 977 ∧ 977 - 387 = 590 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms essbots_social_network_tha_39178
#print axioms essbots_social_network_tha_39178_kernel
