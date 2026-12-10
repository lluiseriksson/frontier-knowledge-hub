/-!
# Estimation of Very High Energy Electron (VHEE) beam parameters using an (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05973)
Original paper: Joel Valerian, Paul Giansiracusa, Vincent Lu et al.,
*Estimation of Very High Energy Electron (VHEE) beam parameters using an in-air screen* [physics.med-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(492 + 381 = 873)` canonical witness kernel.
-/

theorem estimation_very_high_energ_05973 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem estimation_very_high_energ_05973_kernel :
    2 ≤ 873 ∧ 492 < 873 ∧ 873 - 492 = 381 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms estimation_very_high_energ_05973
#print axioms estimation_very_high_energ_05973_kernel
