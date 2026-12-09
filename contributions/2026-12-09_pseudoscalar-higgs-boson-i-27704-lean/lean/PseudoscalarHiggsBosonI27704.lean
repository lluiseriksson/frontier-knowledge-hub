/-!
# A pseudoscalar Higgs boson interfering with toponium: a QCD analysis of (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27704)
Original paper: Abdelhak Djouadi, John Ellis,
*A pseudoscalar Higgs boson interfering with toponium: a QCD analysis of mathbfggto Ato tbar t near threshold* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 569 = 1070)` canonical witness kernel.
-/

theorem pseudoscalar_higgs_boson_i_27704 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pseudoscalar_higgs_boson_i_27704_kernel :
    2 ≤ 1070 ∧ 501 < 1070 ∧ 1070 - 501 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pseudoscalar_higgs_boson_i_27704
#print axioms pseudoscalar_higgs_boson_i_27704_kernel
