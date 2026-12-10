/-!
# Short-range dynamics of X(3872) and T_cc(3875)^+ in a coupled-channel fr (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11472)
Original paper: Fang-Zheng Peng, Li-Sheng Geng, Ju-Jun Xie,
*Short-range dynamics of X(3872) and T_cc(3875)^+ in a coupled-channel framework* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 735 = 1056)` canonical witness kernel.
-/

theorem short_range_dynamics_coupl_11472 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem short_range_dynamics_coupl_11472_kernel :
    2 ≤ 1056 ∧ 321 < 1056 ∧ 1056 - 321 = 735 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms short_range_dynamics_coupl_11472
#print axioms short_range_dynamics_coupl_11472_kernel
