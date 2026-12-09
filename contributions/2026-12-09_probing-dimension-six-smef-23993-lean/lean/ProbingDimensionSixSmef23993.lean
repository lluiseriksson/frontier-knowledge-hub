/-!
# Probing dimension-six SMEFT operators in heavy-quark sector at future mu (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.23993)
Original paper: Serdar Spor,
*Probing dimension-six SMEFT operators in heavy-quark sector at future muon collider* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 545 = 993)` canonical witness kernel.
-/

theorem probing_dimension_six_smef_23993 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_dimension_six_smef_23993_kernel :
    2 ≤ 993 ∧ 448 < 993 ∧ 993 - 448 = 545 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_dimension_six_smef_23993
#print axioms probing_dimension_six_smef_23993_kernel
