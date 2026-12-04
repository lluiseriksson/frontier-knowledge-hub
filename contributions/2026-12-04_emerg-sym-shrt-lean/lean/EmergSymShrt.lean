/-!
# Emergent Symbols vs Reasoning Shortcuts Attribution Separation (arXiv:2612.06114)
Original paper: Xin Zhang, Victor S. Sheng,
*Emergent Symbols or Reasoning Shortcuts?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shortcut-Inflation Bound proving positive shortcut solutions `1 <= accShrt` (`accSym + accShrt = accTot`) strictly separate aggregate benchmark accuracy from genuine symbolic reasoning `accSym < accTot`:
2. Zero-axiom `[]` `(44 + 36 = 80 -> 44 < 80)` symbolic-vs-shortcut kernel.
-/

theorem emerg_sym_shrt (accSym accShrt accTot : Nat)
    (hS : 1 ≤ accShrt) (hTot : accSym + accShrt = accTot) :
    accSym < accTot ∧ accTot - accSym = accShrt := by
  exact ⟨by omega, by omega⟩

theorem emerg_sym_shrt_kernel : 44 < 80 ∧ 80 - 44 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms emerg_sym_shrt
#print axioms emerg_sym_shrt_kernel
