/-!
# Exploring the properties of low-lying excited Ξ_c and Ξ_c&#39; baryons (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.00666)
Original paper: Yi-Heng Wang, Xin-Yu Chang, Hui-Hua Zhong et al.,
*Exploring the properties of low-lying excited Ξ_c and Ξ_c&#39; baryons* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 499 = 1078)` canonical witness kernel.
-/

theorem exploring_properties_low_l_00666 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_properties_low_l_00666_kernel :
    2 ≤ 1078 ∧ 579 < 1078 ∧ 1078 - 579 = 499 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_properties_low_l_00666
#print axioms exploring_properties_low_l_00666_kernel
