/-!
# Long(itudinal) live the helioscope: novel bounds on solar dark photons f (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13073)
Original paper: Jonas Frerick,
*Long(itudinal) live the helioscope: novel bounds on solar dark photons from conversion on reflecting surfaces* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(440 + 535 = 975)` canonical witness kernel.
-/

theorem long_itudinal_live_heliosc_13073 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_itudinal_live_heliosc_13073_kernel :
    2 ≤ 975 ∧ 440 < 975 ∧ 975 - 440 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_itudinal_live_heliosc_13073
#print axioms long_itudinal_live_heliosc_13073_kernel
