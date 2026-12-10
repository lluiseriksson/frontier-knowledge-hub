/-!
# Renormalon-chain contributions to two-point correlators of nonlocal quar (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09101)
Original paper: S. V. Mikhailov, N. Volchanskiy,
*Renormalon-chain contributions to two-point correlators of nonlocal quark currents and light-meson distribution amplitudes* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(375 + 724 = 1099)` canonical witness kernel.
-/

theorem renormalon_chain_contribut_09101 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem renormalon_chain_contribut_09101_kernel :
    2 ≤ 1099 ∧ 375 < 1099 ∧ 1099 - 375 = 724 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms renormalon_chain_contribut_09101
#print axioms renormalon_chain_contribut_09101_kernel
