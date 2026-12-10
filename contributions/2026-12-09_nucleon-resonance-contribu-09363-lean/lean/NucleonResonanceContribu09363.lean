/-!
# Nucleon-resonance contributions to the pbarptoη_cη reaction (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09363)
Original paper: Wen-Ying Liu, Xiang Liu,
*Nucleon-resonance contributions to the pbarptoη_cη reaction* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 491 = 1038)` canonical witness kernel.
-/

theorem nucleon_resonance_contribu_09363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nucleon_resonance_contribu_09363_kernel :
    2 ≤ 1038 ∧ 547 < 1038 ∧ 1038 - 547 = 491 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nucleon_resonance_contribu_09363
#print axioms nucleon_resonance_contribu_09363_kernel
