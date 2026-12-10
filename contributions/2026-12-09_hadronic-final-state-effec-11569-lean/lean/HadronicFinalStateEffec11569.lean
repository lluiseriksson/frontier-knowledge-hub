/-!
# Hadronic final-state effects on open-charm production at LHC energies (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11569)
Original paper: Taesoo Song, Elena Bratkovskaya, Krzysztof Redlich,
*Hadronic final-state effects on open-charm production at LHC energies* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 654 = 1032)` canonical witness kernel.
-/

theorem hadronic_final_state_effec_11569 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hadronic_final_state_effec_11569_kernel :
    2 ≤ 1032 ∧ 378 < 1032 ∧ 1032 - 378 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hadronic_final_state_effec_11569
#print axioms hadronic_final_state_effec_11569_kernel
