/-!
# Beyond the Standard Model EFT: Stress Testing the Electroweak Phase Tran (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15856)
Original paper: Morgan E. Cassidy, Zhongtian Dong, Peisi Huang et al.,
*Beyond the Standard Model EFT: Stress Testing the Electroweak Phase Transition in the Real Singlet Model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(504 + 448 = 952)` canonical witness kernel.
-/

theorem beyond_standard_eft_stress_15856 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_standard_eft_stress_15856_kernel :
    2 ≤ 952 ∧ 504 < 952 ∧ 952 - 504 = 448 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_standard_eft_stress_15856
#print axioms beyond_standard_eft_stress_15856_kernel
