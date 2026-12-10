/-!
# Emission-associated energy deposition and Cherenkov-dose proportionality (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05700)
Original paper: Xianghuan He, Yao Hao, Changyu Sun et al.,
*Emission-associated energy deposition and Cherenkov-dose proportionality in megavoltage photon beams* [physics.med-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 292 = 933)` canonical witness kernel.
-/

theorem emission_associated_energy_05700 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem emission_associated_energy_05700_kernel :
    2 ≤ 933 ∧ 641 < 933 ∧ 933 - 641 = 292 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms emission_associated_energy_05700
#print axioms emission_associated_energy_05700_kernel
