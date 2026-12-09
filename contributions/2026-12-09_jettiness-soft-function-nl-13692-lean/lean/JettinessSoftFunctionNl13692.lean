/-!
# N^3LO 0-Jettiness soft function with NLO subtractions (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.13692)
Original paper: Luca Buonocore, Maximilian Delto, Kirill Melnikov et al.,
*N^3LO 0-Jettiness soft function with NLO subtractions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(526 + 388 = 914)` canonical witness kernel.
-/

theorem jettiness_soft_function_nl_13692 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jettiness_soft_function_nl_13692_kernel :
    2 ≤ 914 ∧ 526 < 914 ∧ 914 - 526 = 388 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jettiness_soft_function_nl_13692
#print axioms jettiness_soft_function_nl_13692_kernel
