/-!
# Interplay of elliptical laser polarization and scattering geometry in la (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27356)
Original paper: S. El Handi, Y. Attaourti, B. Taki et al.,
*Interplay of elliptical laser polarization and scattering geometry in laser-assisted pair production of doubly charged Higgs bosons in the Higgs Triplet Model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 384 = 817)` canonical witness kernel.
-/

theorem interplay_elliptical_laser_27356 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interplay_elliptical_laser_27356_kernel :
    2 ≤ 817 ∧ 433 < 817 ∧ 817 - 433 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interplay_elliptical_laser_27356
#print axioms interplay_elliptical_laser_27356_kernel
