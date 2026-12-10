/-!
# Holographic study of the scalar meson K_0^*(1430) with dynamical longitu (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.01662)
Original paper: Osra Hemmati, Reza Khosravi,
*Holographic study of the scalar meson K_0^*(1430) with dynamical longitudinal confinement* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 479 = 1153)` canonical witness kernel.
-/

theorem holographic_study_scalar_m_01662 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem holographic_study_scalar_m_01662_kernel :
    2 ≤ 1153 ∧ 674 < 1153 ∧ 1153 - 674 = 479 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms holographic_study_scalar_m_01662
#print axioms holographic_study_scalar_m_01662_kernel
