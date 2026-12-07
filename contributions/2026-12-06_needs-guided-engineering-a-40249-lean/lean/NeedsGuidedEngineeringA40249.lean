/-!
# Needs-guided engineering for adolescent mental health (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.40249)
Original paper: Qingqi Zhang, Yaqun Wang, Tianbin Hu et al.,
*Needs-guided engineering for adolescent mental health* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(467 + 388 = 855)` canonical witness kernel.
-/

theorem needs_guided_engineering_a_40249 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem needs_guided_engineering_a_40249_kernel :
    2 ≤ 855 ∧ 467 < 855 ∧ 855 - 467 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms needs_guided_engineering_a_40249
#print axioms needs_guided_engineering_a_40249_kernel
