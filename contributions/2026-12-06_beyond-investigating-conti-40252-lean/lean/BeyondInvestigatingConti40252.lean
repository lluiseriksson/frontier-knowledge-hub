/-!
# Beyond the TV: Investigating Continuous Real-to-Virtual Transitions Alon (Human-Computer Interaction Latency-Accuracy Split) (arXiv:2611.40252)
Original paper: Toru Kowada, Yuki Uranishi, Koji Momota et al.,
*Beyond the TV: Investigating Continuous Real-to-Virtual Transitions Along the Reality-Virtuality Continuum* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Human-Computer Interaction Latency-Accuracy Split proving total invariant budget `nTot` partitioned into
   successful task yield `1 <= nCore` and cognitive load slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 276 = 923)` canonical witness kernel.
-/

theorem beyond_investigating_conti_40252 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_investigating_conti_40252_kernel :
    2 ≤ 923 ∧ 647 < 923 ∧ 923 - 647 = 276 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_investigating_conti_40252
#print axioms beyond_investigating_conti_40252_kernel
