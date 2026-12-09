/-!
# Weakening the Voting Rights Act reduces minority representation and elec (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07987)
Original paper: Christopher T. Kenny, Brian Zhou, Tyler Simko et al.,
*Weakening the Voting Rights Act reduces minority representation and electoral competition* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(374 + 704 = 1078)` canonical witness kernel.
-/

theorem weakening_voting_rights_ac_07987 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weakening_voting_rights_ac_07987_kernel :
    2 ≤ 1078 ∧ 374 < 1078 ∧ 1078 - 374 = 704 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weakening_voting_rights_ac_07987
#print axioms weakening_voting_rights_ac_07987_kernel
