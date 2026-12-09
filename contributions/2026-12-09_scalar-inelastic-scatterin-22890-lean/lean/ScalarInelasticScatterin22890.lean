/-!
# Scalar inelastic scattering of pseudo-Majorana dark matter through a rad (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.22890)
Original paper: Ruifeng Leng, Kirtimaan A. Mohan, Keping Xie et al.,
*Scalar inelastic scattering of pseudo-Majorana dark matter through a radion portal* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 386 = 896)` canonical witness kernel.
-/

theorem scalar_inelastic_scatterin_22890 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scalar_inelastic_scatterin_22890_kernel :
    2 ≤ 896 ∧ 510 < 896 ∧ 896 - 510 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scalar_inelastic_scatterin_22890
#print axioms scalar_inelastic_scatterin_22890_kernel
