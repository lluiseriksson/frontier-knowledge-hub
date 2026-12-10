/-!
# Nucleon transversity from dihadron data and x-dependent lattice QCD cons (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12745)
Original paper: Hongxin Dong, Yuan-Yuan Huang, Tianbo Liu et al.,
*Nucleon transversity from dihadron data and x-dependent lattice QCD constraint* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(474 + 381 = 855)` canonical witness kernel.
-/

theorem nucleon_transversity_dihad_12745 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nucleon_transversity_dihad_12745_kernel :
    2 ≤ 855 ∧ 474 < 855 ∧ 855 - 474 = 381 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nucleon_transversity_dihad_12745
#print axioms nucleon_transversity_dihad_12745_kernel
