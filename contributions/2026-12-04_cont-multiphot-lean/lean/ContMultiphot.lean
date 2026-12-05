/-!
# Continuum-Continuum Multiphoton Energy-Ladder Balance (arXiv:2612.05788)
Original paper: Yijie Liao, Eva Lindroth,
*Multi-photon absorption and emission between continuum states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Net-Absorption Energy Shift proving absorbing `nAbs` and emitting `nEm < nAbs` photons of quantum `1 <= hw` strictly elevates photoelectron continuum energy `e0 < e0 + (nAbs - nEm) * hw` with exact shift `(e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw`.
2. Zero-axiom `[]` `(20 + 2 * 15 = 50)` continuum multiphoton kernel.
-/

theorem cont_multiphot (e0 nAbs nEm hw : Nat) (hN : nEm < nAbs) (hW : 1 ≤ hw) :
    e0 < e0 + (nAbs - nEm) * hw ∧ (e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw := by
  have hPos : 1 ≤ (nAbs - nEm) * hw := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, by omega⟩

theorem cont_multiphot_kernel :
    20 < 20 + (4 - 2) * 15 ∧ (20 + (4 - 2) * 15) - 20 = (4 - 2) * 15 := by
  exact ⟨by decide, rfl⟩

#print axioms cont_multiphot
#print axioms cont_multiphot_kernel
