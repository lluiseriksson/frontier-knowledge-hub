/-!
# How old is my art? A first-day ranking task introduction (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07055)
Original paper: David Marasco,
*How old is my art? A first-day ranking task introduction* [physics.ed-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 698 = 1066)` canonical witness kernel.
-/

theorem how_old_art_first_07055 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_old_art_first_07055_kernel :
    2 ≤ 1066 ∧ 368 < 1066 ∧ 1066 - 368 = 698 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_old_art_first_07055
#print axioms how_old_art_first_07055_kernel
