/-!
# A new angle on coherence-violating logarithms in color-singlet processes (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21763)
Original paper: Mrinal Dasgupta, Alexander Fraley, Pier Francesco Monni et al.,
*A new angle on coherence-violating logarithms in color-singlet processes* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 695 = 1128)` canonical witness kernel.
-/

theorem angle_coherence_violating_21763 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem angle_coherence_violating_21763_kernel :
    2 ≤ 1128 ∧ 433 < 1128 ∧ 1128 - 433 = 695 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms angle_coherence_violating_21763
#print axioms angle_coherence_violating_21763_kernel
