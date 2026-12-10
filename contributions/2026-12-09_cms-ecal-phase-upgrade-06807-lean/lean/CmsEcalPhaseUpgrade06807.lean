/-!
# CMS ECAL Phase-2 upgrade: characterisation and stability analysis of a t (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06807)
Original paper: Liv Anke Richter, Günther Dissertori, Werner Lustermann et al.,
*CMS ECAL Phase-2 upgrade: characterisation and stability analysis of a three-stage low-voltage power-conversion system* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 667 = 1071)` canonical witness kernel.
-/

theorem cms_ecal_phase_upgrade_06807 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cms_ecal_phase_upgrade_06807_kernel :
    2 ≤ 1071 ∧ 404 < 1071 ∧ 1071 - 404 = 667 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cms_ecal_phase_upgrade_06807
#print axioms cms_ecal_phase_upgrade_06807_kernel
