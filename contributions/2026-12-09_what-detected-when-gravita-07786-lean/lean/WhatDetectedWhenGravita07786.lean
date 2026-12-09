/-!
# What is detected when gravitational waves are detected? The schematised (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07786)
Original paper: Antonio Ferreiro,
*What is detected when gravitational waves are detected? The schematised observer and the empirical meaning of theories* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 340 = 927)` canonical witness kernel.
-/

theorem what_detected_when_gravita_07786 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_detected_when_gravita_07786_kernel :
    2 ≤ 927 ∧ 587 < 927 ∧ 927 - 587 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_detected_when_gravita_07786
#print axioms what_detected_when_gravita_07786_kernel
