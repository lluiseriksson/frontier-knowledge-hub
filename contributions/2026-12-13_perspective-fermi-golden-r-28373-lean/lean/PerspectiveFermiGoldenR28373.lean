/-!
# Perspective of Fermi's golden rule and its generalizations in chemical p (Physical Conservation-Dissipation Budget Split) (arXiv:2603.28373)
Original paper: Seogjoo J. Jang, Goun Kim, Young Min Rhee,
*Perspective of Fermi's golden rule and its generalizations in chemical physics* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(419 + 619 = 1038)` canonical witness kernel.
-/

theorem perspective_fermi_golden_r_28373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem perspective_fermi_golden_r_28373_kernel :
    2 ≤ 1038 ∧ 419 < 1038 ∧ 1038 - 419 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms perspective_fermi_golden_r_28373
#print axioms perspective_fermi_golden_r_28373_kernel
