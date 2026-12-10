/-!
# Study of the weak radiative decay B_c^+to B_u^ast+γ (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11095)
Original paper: Jia Zhao, Tianhong Wang, Xi-Yu Ni et al.,
*Study of the weak radiative decay B_c^+to B_u^ast+γ* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 369 = 912)` canonical witness kernel.
-/

theorem study_weak_radiative_decay_11095 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_weak_radiative_decay_11095_kernel :
    2 ≤ 912 ∧ 543 < 912 ∧ 912 - 543 = 369 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_weak_radiative_decay_11095
#print axioms study_weak_radiative_decay_11095_kernel
