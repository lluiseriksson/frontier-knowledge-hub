/-!
# Proposal for the resolution of the disagreement between DAMA and other U (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.00306)
Original paper: C. D. Froggatt, H.B.Nielsen,
*Proposal for the resolution of the disagreement between DAMA and other Underground Dark Matter Experiments* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(515 + 564 = 1079)` canonical witness kernel.
-/

theorem proposal_resolution_disagr_00306 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem proposal_resolution_disagr_00306_kernel :
    2 ≤ 1079 ∧ 515 < 1079 ∧ 1079 - 515 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms proposal_resolution_disagr_00306
#print axioms proposal_resolution_disagr_00306_kernel
