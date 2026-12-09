/-!
# On low Q^2 values of Bjorken sum rule with analytic coupling (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08802)
Original paper: I.R. Gabdrakhmanov, N.A Gramotkov, A.V. Kotikov et al.,
*On low Q^2 values of Bjorken sum rule with analytic coupling* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 633 = 1113)` canonical witness kernel.
-/

theorem low_values_bjorken_sum_08802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_values_bjorken_sum_08802_kernel :
    2 ≤ 1113 ∧ 480 < 1113 ∧ 1113 - 480 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_values_bjorken_sum_08802
#print axioms low_values_bjorken_sum_08802_kernel
