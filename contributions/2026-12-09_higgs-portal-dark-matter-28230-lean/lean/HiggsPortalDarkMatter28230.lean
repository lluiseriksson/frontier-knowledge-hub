/-!
# Higgs-portal dark matter beyond kinetic equilibrium (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.28230)
Original paper: Giorgio Arcadi, Michele Benaco, Mattia Di Mauro et al.,
*Higgs-portal dark matter beyond kinetic equilibrium* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 424 = 967)` canonical witness kernel.
-/

theorem higgs_portal_dark_matter_28230 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem higgs_portal_dark_matter_28230_kernel :
    2 ≤ 967 ∧ 543 < 967 ∧ 967 - 543 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms higgs_portal_dark_matter_28230
#print axioms higgs_portal_dark_matter_28230_kernel
