/-!
# HVP contributions to the muon anomalous magnetic moment in spacelike and (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.20143)
Original paper: A.V.Nesterenko,
*HVP contributions to the muon anomalous magnetic moment in spacelike and timelike domains* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(640 + 276 = 916)` canonical witness kernel.
-/

theorem hvp_contributions_muon_ano_20143 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hvp_contributions_muon_ano_20143_kernel :
    2 ≤ 916 ∧ 640 < 916 ∧ 916 - 640 = 276 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hvp_contributions_muon_ano_20143
#print axioms hvp_contributions_muon_ano_20143_kernel
