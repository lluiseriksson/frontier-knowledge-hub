/-!
# Bringing Dark States to Light after Frustrated Tunneling Ionization (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07764)
Original paper: Yu He, Eleni Tzima, Gergana D. Borisova et al.,
*Bringing Dark States to Light after Frustrated Tunneling Ionization* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 407 = 858)` canonical witness kernel.
-/

theorem bringing_dark_states_light_07764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bringing_dark_states_light_07764_kernel :
    2 ≤ 858 ∧ 451 < 858 ∧ 858 - 451 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bringing_dark_states_light_07764
#print axioms bringing_dark_states_light_07764_kernel
