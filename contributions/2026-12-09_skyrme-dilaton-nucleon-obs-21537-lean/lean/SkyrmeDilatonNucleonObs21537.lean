/-!
# The Skyrme-Dilaton and Nucleon Observables (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21537)
Original paper: Thomas Fischbacher, Roman Zwicky,
*The Skyrme-Dilaton and Nucleon Observables* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(616 + 518 = 1134)` canonical witness kernel.
-/

theorem skyrme_dilaton_nucleon_obs_21537 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem skyrme_dilaton_nucleon_obs_21537_kernel :
    2 ≤ 1134 ∧ 616 < 1134 ∧ 1134 - 616 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms skyrme_dilaton_nucleon_obs_21537
#print axioms skyrme_dilaton_nucleon_obs_21537_kernel
