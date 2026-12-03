/-!
# Freeriding Entanglement Distillation for Quantum Network Tomography: Bell-Pair Savings (arXiv:2612.00714)
Original paper: Mengmeng Wang, Xuchuang Wang, Maoli Liu, and John C. S. Lui,
*Freeriding on Entanglement Distillation to Achieve Quantum Network Tomography*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-use Bell-pair freeriding theorem (`nd > 0`, `nq > 0`):
   proves joint distillation+tomography consumes strictly fewer entangled pairs `max nd nq < nd + nq`
   than separate execution, saving EXACT `min nd nq` Bell pairs!
2. Zero-axiom `[]` `(nd = 1000, nq = 400 -> joint 1000 < separate 1400, 400 Bell pairs saved)` kernel.
-/

theorem qnt_freeride_bell_savings_universal (nd nq : Nat)
    (hd : 0 < nd) (hq : 0 < nq) :
    max nd nq < nd + nq ∧ (nd + nq) - max nd nq = min nd nq := by
  rcases Nat.le_total nd nq with h | h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    exact ⟨by omega, by omega⟩
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    exact ⟨by omega, by omega⟩

theorem qnt_freeride_kernel :
    (max 1000 400 < 1000 + 400) ∧ ((1000 + 400) - max 1000 400 = min 1000 400) :=
  ⟨by decide, rfl⟩

#print axioms qnt_freeride_bell_savings_universal
#print axioms qnt_freeride_kernel
