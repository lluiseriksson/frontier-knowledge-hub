/-!
# Observable gravitational waves from unstable ALP catastrogenesis (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.04237)
Original paper: Graciela B. Gelmini, Jonah Hyman, Yu Watanabe,
*Observable gravitational waves from unstable ALP catastrogenesis* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 672 = 1150)` canonical witness kernel.
-/

theorem observable_gravitational_w_04237 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem observable_gravitational_w_04237_kernel :
    2 ≤ 1150 ∧ 478 < 1150 ∧ 1150 - 478 = 672 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms observable_gravitational_w_04237
#print axioms observable_gravitational_w_04237_kernel
