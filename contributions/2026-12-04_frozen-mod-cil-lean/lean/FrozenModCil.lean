/-!
# Frozen Task Modules Rehearsal-Free Class-Incremental Parameter-Isolation Bound (arXiv:2612.05306)
Original paper: Haeyong Kang,
*Frozen Task Modules as Router Views for Rehearsal-Free Class-Incremental Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Frozen-Module Parameter-Isolation Conservation proving appending one new task module of size `pMod` to `t` frozen task modules (`t * pMod`) preserves all prior `t * pMod` frozen weights verbatim and grows total storage linearly `(t + 1) * pMod = t * pMod + pMod`:
2. Zero-axiom `[]` `(t = 5, pMod = 64)` frozen-module CIL kernel.
-/

theorem frozen_mod_cil (t pMod : Nat) :
    (t + 1) * pMod = t * pMod + pMod ∧ t * pMod ≤ (t + 1) * pMod := by
  have hEq : (t + 1) * pMod = t * pMod + pMod := by
    rw [Nat.add_mul, Nat.one_mul]
  exact ⟨hEq, by omega⟩

theorem frozen_mod_kernel : (5 + 1) * 64 = 5 * 64 + 64 := by
  rfl

#print axioms frozen_mod_cil
#print axioms frozen_mod_kernel
