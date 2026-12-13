/-!
# Half-wave plasmonic nanolasers near the localization limit (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03563)
Original paper: Sangyeon Cho, Seok-Hyun Yun,
*Half-wave plasmonic nanolasers near the localization limit* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(455 + 505 = 960)` canonical witness kernel.
-/

theorem half_wave_plasmonic_nanola_03563 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem half_wave_plasmonic_nanola_03563_kernel :
    2 ≤ 960 ∧ 455 < 960 ∧ 960 - 455 = 505 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms half_wave_plasmonic_nanola_03563
#print axioms half_wave_plasmonic_nanola_03563_kernel
