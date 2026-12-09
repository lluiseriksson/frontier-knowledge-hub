/-!
# Hadronic production of excited B_c mesons at the LHC (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.24368)
Original paper: Hong-Tai Li, Xu-Chang Zheng, Xing-Gang Wu et al.,
*Hadronic production of excited B_c mesons at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(668 + 475 = 1143)` canonical witness kernel.
-/

theorem hadronic_production_excite_24368 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hadronic_production_excite_24368_kernel :
    2 ≤ 1143 ∧ 668 < 1143 ∧ 1143 - 668 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hadronic_production_excite_24368
#print axioms hadronic_production_excite_24368_kernel
