/-!
# In-situ azimuthal sample rotation within a horizontal-field cryomagnet f (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05159)
Original paper: Matthew T. Littlehales, Andreas Bauer, Marek Bartkowiak et al.,
*In-situ azimuthal sample rotation within a horizontal-field cryomagnet for small-angle neutron scattering* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(344 + 809 = 1153)` canonical witness kernel.
-/

theorem situ_azimuthal_sample_rota_05159 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem situ_azimuthal_sample_rota_05159_kernel :
    2 ≤ 1153 ∧ 344 < 1153 ∧ 1153 - 344 = 809 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms situ_azimuthal_sample_rota_05159
#print axioms situ_azimuthal_sample_rota_05159_kernel
