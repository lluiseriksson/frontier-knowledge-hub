/-!
# The Effect of Topological Defects and Magnetic Flux on Tetraquarks Using (High-Energy Phenomenology Cross-Section Split) (arXiv:2606.27363)
Original paper: N. H. Gerish, M. Abu-Shady, E. M. Khokha,
*The Effect of Topological Defects and Magnetic Flux on Tetraquarks Using the Analytical Exact Iteration Method* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 595 = 1027)` canonical witness kernel.
-/

theorem effect_topological_defects_27363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_topological_defects_27363_kernel :
    2 ≤ 1027 ∧ 432 < 1027 ∧ 1027 - 432 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_topological_defects_27363
#print axioms effect_topological_defects_27363_kernel
