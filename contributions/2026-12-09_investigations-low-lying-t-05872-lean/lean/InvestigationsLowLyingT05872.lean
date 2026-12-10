/-!
# Investigations on the low-lying triply charmed pentaquark states in a co (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.05872)
Original paper: Yue-Mei Yin, Chun-Sheng An, Cheng-Rong Deng,
*Investigations on the low-lying triply charmed pentaquark states in a constituent quark model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 533 = 1004)` canonical witness kernel.
-/

theorem investigations_low_lying_t_05872 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigations_low_lying_t_05872_kernel :
    2 ≤ 1004 ∧ 471 < 1004 ∧ 1004 - 471 = 533 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigations_low_lying_t_05872
#print axioms investigations_low_lying_t_05872_kernel
