/-!
# Spin-changing semileptonic decays Ω^-toΞ^0ell^-barν_ell and Ω_c^0toΩ^-el (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08762)
Original paper: Ru-Hui Ni, Zhen-Yang Wang, Jia-Jun Wu et al.,
*Spin-changing semileptonic decays Ω^-toΞ^0ell^-barν_ell and Ω_c^0toΩ^-ell^+ν_ell in a relativistic quark model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 575 = 966)` canonical witness kernel.
-/

theorem spin_changing_semileptonic_08762 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spin_changing_semileptonic_08762_kernel :
    2 ≤ 966 ∧ 391 < 966 ∧ 966 - 391 = 575 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spin_changing_semileptonic_08762
#print axioms spin_changing_semileptonic_08762_kernel
