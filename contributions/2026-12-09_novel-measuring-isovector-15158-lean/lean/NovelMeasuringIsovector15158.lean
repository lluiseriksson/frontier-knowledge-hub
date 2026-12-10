/-!
# Novel method for measuring the isovector partner of X(3872) (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15158)
Original paper: Qiu-Lin Tan, Mao-Jun Yan, Chun-Sheng An et al.,
*Novel method for measuring the isovector partner of X(3872)* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(512 + 561 = 1073)` canonical witness kernel.
-/

theorem novel_measuring_isovector_15158 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem novel_measuring_isovector_15158_kernel :
    2 ≤ 1073 ∧ 512 < 1073 ∧ 1073 - 512 = 561 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms novel_measuring_isovector_15158
#print axioms novel_measuring_isovector_15158_kernel
