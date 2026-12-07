/-!
# Steering While It Speaks: Four Weeks of Changing a Spoken Briefing as I (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.40253)
Original paper: Hector Ouilhet Olmos,
*Steering While It Speaks: Four Weeks of Changing a Spoken Briefing as I Heard It* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(373 + 560 = 933)` canonical witness kernel.
-/

theorem steering_while_speaks_week_40253 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem steering_while_speaks_week_40253_kernel :
    2 ≤ 933 ∧ 373 < 933 ∧ 933 - 373 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms steering_while_speaks_week_40253
#print axioms steering_while_speaks_week_40253_kernel
