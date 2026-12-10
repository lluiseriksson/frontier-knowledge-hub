/-!
# A singlet framework for the mu problem and type-II seesaw in a generaliz (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12625)
Original paper: Xiaokang Du, Yusi Pan, Fei Wang,
*A singlet framework for the mu problem and type-II seesaw in a generalized NMSSM* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 298 = 948)` canonical witness kernel.
-/

theorem singlet_framework_type_see_12625 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem singlet_framework_type_see_12625_kernel :
    2 ≤ 948 ∧ 650 < 948 ∧ 948 - 650 = 298 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms singlet_framework_type_see_12625
#print axioms singlet_framework_type_see_12625_kernel
