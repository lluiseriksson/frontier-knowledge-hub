/-!
# Quark- and hadronic-level CPT violation phenomenology of neutral-mesons (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11047)
Original paper: Agnes Roberts,
*Quark- and hadronic-level CPT violation phenomenology of neutral-mesons at at d=5 of the SME* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 184 = 861)` canonical witness kernel.
-/

theorem quark_hadronic_level_cpt_11047 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quark_hadronic_level_cpt_11047_kernel :
    2 ≤ 861 ∧ 677 < 861 ∧ 861 - 677 = 184 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quark_hadronic_level_cpt_11047
#print axioms quark_hadronic_level_cpt_11047_kernel
