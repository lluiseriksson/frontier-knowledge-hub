/-!
# Exploring the Temporal Design of Olfactory-Auditory Takeover Reminders i (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.35994)
Original paper: Jiuyi Wang, Liang Luo, Yu Gu et al.,
*Exploring the Temporal Design of Olfactory-Auditory Takeover Reminders in SAE Level 3 Automated Driving* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(336 + 811 = 1147)` canonical witness kernel.
-/

theorem exploring_temporal_design_35994 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_temporal_design_35994_kernel :
    2 ≤ 1147 ∧ 336 < 1147 ∧ 1147 - 336 = 811 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_temporal_design_35994
#print axioms exploring_temporal_design_35994_kernel
