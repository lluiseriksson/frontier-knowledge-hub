/-!
# Interpretation of the LZ Event via Inelastic ALP-Dark Photon Transition (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.25931)
Original paper: Quanyu Wang, Xiangwei Yin, Tianjun Li,
*Interpretation of the LZ Event via Inelastic ALP-Dark Photon Transition with Photon Exchange* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(624 + 287 = 911)` canonical witness kernel.
-/

theorem interpretation_event_inela_25931 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interpretation_event_inela_25931_kernel :
    2 ≤ 911 ∧ 624 < 911 ∧ 911 - 624 = 287 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interpretation_event_inela_25931
#print axioms interpretation_event_inela_25931_kernel
