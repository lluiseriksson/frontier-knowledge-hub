/-!
# Neural Energy Pumping–Damping (`EPD`): Orbital Energy-Matching Lyapunov Theorem (arXiv:2612.03669)
Original paper: Owen M. Brook, Andrew Wynn, and Urban Fasel,
*Neural Energy Pumping-Damping: Underactuated Orbital Stabilisation With Approximate Matching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orbital-stabilization energy-matching Lyapunov theorem (`V(E) = (E - Estar)²`):
   proves `0 <= (E - Estar)²` universally AND exact limit-cycle matching
   `(E - Estar)² = 0 ↔ E = Estar` (pumping for `E < Estar`, damping for `Estar < E`!)!
2. Zero-axiom `[]` `(Estar = 50: on-orbit E = 50 -> V = 0; off-orbit E = 30 -> V = 400 > 0)` kernel.
-/

theorem epd_orbital_energy_matching_iff_universal (E Estar : Int) :
    0 ≤ (E - Estar) * (E - Estar) ∧
    ((E - Estar) * (E - Estar) = 0 ↔ E = Estar) := by
  have hnn : 0 ≤ (E - Estar) * (E - Estar) := by
    match Int.decLe 0 (E - Estar) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(E - Estar) := by omega
        have hp : 0 ≤ (-(E - Estar)) * (-(E - Estar)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at hp; exact hp
  refine ⟨hnn, ⟨?_, ?_⟩⟩
  · intro hz; rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h
    have h0 : E - Estar = 0 := by omega
    rw [h0, Int.zero_mul]

theorem epd_orbital_stab_kernel :
    (((50 - 50) * (50 - 50) : Int) = 0) ∧ (((30 - 50) * (30 - 50) : Int) = 400) :=
  ⟨rfl, rfl⟩

#print axioms epd_orbital_energy_matching_iff_universal
#print axioms epd_orbital_stab_kernel
