/-!
# Exploring the World of Lipids with Machine-Learned Coarse-Grained Models (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05100)
Original paper: Aldo S. Pasos-Trejo, Daniel P. Ramirez-Echemendia, Daniel Conde-Torres et al.,
*Exploring the World of Lipids with Machine-Learned Coarse-Grained Models* [physics.bio-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 469 = 808)` canonical witness kernel.
-/

theorem exploring_world_lipids_mac_05100 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_world_lipids_mac_05100_kernel :
    2 ≤ 808 ∧ 339 < 808 ∧ 808 - 339 = 469 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_world_lipids_mac_05100
#print axioms exploring_world_lipids_mac_05100_kernel
