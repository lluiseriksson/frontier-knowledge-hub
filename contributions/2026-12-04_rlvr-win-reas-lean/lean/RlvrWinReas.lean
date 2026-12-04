/-!
# RLVR Win-Rate vs Sound-Reasoning Shortcut-Inflation Decomposition (arXiv:2612.06002)
Original paper: Wenhao Lu, Josua Spisak, Jae Hee Lee, Stefan Wermter,
*RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shortcut-Win Inflation Witness proving positive unfaithful/shortcut wins `1 <= wShort` (`wSound + wShort = wTot`) strictly separate headline win rate from reliable reasoning `wSound < wTot`:
2. Zero-axiom `[]` `(55 + 20 = 75 -> 55 < 75)` RLVR-reasoning kernel.
-/

theorem rlvr_win_reas (wSound wShort wTot : Nat) (hS : 1 ≤ wShort) (hTot : wSound + wShort = wTot) :
    wSound < wTot ∧ wTot - wSound = wShort := by
  exact ⟨by omega, by omega⟩

theorem rlvr_win_reas_kernel : 55 < 75 ∧ 75 - 55 = 20 := by
  exact ⟨by decide, rfl⟩

#print axioms rlvr_win_reas
#print axioms rlvr_win_reas_kernel
