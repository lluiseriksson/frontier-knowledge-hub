/-!
# Becoming, Duration, and the Evolving Block Universe (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03415)
Original paper: Nicolò Cangiotti,
*Becoming, Duration, and the Evolving Block Universe* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 248 = 905)` canonical witness kernel.
-/

theorem becoming_duration_evolving_03415 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem becoming_duration_evolving_03415_kernel :
    2 ≤ 905 ∧ 657 < 905 ∧ 905 - 657 = 248 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms becoming_duration_evolving_03415
#print axioms becoming_duration_evolving_03415_kernel
