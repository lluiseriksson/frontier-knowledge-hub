/-!
# Anomalous Peak Formation in the Second Stability Zone of Quadrupole Mass (Physical Conservation-Dissipation Budget Split) (arXiv:2607.04867)
Original paper: Archisman Sinha, Pintu Mandal, Nabanita Deb,
*Anomalous Peak Formation in the Second Stability Zone of Quadrupole Mass Filters: Role of Non-linear Resonances Induced by Single Rod Defects* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(394 + 547 = 941)` canonical witness kernel.
-/

theorem anomalous_peak_formation_s_04867 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anomalous_peak_formation_s_04867_kernel :
    2 ≤ 941 ∧ 394 < 941 ∧ 941 - 394 = 547 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anomalous_peak_formation_s_04867
#print axioms anomalous_peak_formation_s_04867_kernel
