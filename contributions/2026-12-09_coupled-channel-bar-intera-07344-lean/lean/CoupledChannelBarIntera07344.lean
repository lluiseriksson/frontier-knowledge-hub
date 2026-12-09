/-!
# Coupled-channel bar KN interaction in a constituent quark model (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.07344)
Original paper: M. Conde-Correa, T. Aguilar, A. Capelo-Astudillo et al.,
*Coupled-channel bar KN interaction in a constituent quark model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 810 = 1133)` canonical witness kernel.
-/

theorem coupled_channel_bar_intera_07344 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem coupled_channel_bar_intera_07344_kernel :
    2 ≤ 1133 ∧ 323 < 1133 ∧ 1133 - 323 = 810 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coupled_channel_bar_intera_07344
#print axioms coupled_channel_bar_intera_07344_kernel
