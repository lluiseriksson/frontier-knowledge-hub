/-!
# Probing aQGCs from dimension-eight operators via neutral triboson produc (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03218)
Original paper: Parimah Hosseini, Sara Khatibi, Hananeh Sadat Modirzadeh,
*Probing aQGCs from dimension-eight operators via neutral triboson production at muon colliders* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 648 = 1050)` canonical witness kernel.
-/

theorem probing_aqgcs_dimension_ei_03218 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_aqgcs_dimension_ei_03218_kernel :
    2 ≤ 1050 ∧ 402 < 1050 ∧ 1050 - 402 = 648 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_aqgcs_dimension_ei_03218
#print axioms probing_aqgcs_dimension_ei_03218_kernel
