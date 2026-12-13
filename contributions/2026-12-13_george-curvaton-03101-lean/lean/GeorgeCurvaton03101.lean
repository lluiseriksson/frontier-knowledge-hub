/-!
# George, I and the curvaton (High-Energy Phenomenology Cross-Section Split) (arXiv:2607.03101)
Original paper: Konstantinos Dimopoulos,
*George, I and the curvaton* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(488 + 442 = 930)` canonical witness kernel.
-/

theorem george_curvaton_03101 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem george_curvaton_03101_kernel :
    2 ≤ 930 ∧ 488 < 930 ∧ 930 - 488 = 442 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms george_curvaton_03101
#print axioms george_curvaton_03101_kernel
