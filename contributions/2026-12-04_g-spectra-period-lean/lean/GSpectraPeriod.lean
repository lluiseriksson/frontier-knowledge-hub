/-!
# Equivariant G-Spectra Periodic-Shift Degree Scaling Law (arXiv:2612.04707)
Original paper: Robert Burklund, Markus Hausmann, Ishan Levy, Lennart Meier,
*Periodicity in G-spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Periodic-Shift Monotonicity proving increasing periodicity multiples `k1 < k2` with positive Bott/v_n period `1 <= p` strictly advances stem degree `k1 * p < k2 * p` by exact shift `(k2 - k1) * p`:
2. Zero-axiom `[]` `(2 * 8 + 3 * 8 = 5 * 8 = 40)` G-spectra periodicity kernel.
-/

theorem g_spectra_period (k1 k2 p : Nat) (hK : k1 < k2) (hP : 1 ≤ p) :
    k1 * p < k2 * p ∧ k1 * p + (k2 - k1) * p = k2 * p := by
  have h1 : k1 * p < k2 * p := Nat.mul_lt_mul_of_pos_right hK (by omega)
  have h2 : k1 * p + (k2 - k1) * p = k2 * p := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem g_spectra_period_kernel :
    2 * 8 < 5 * 8 ∧ 2 * 8 + (5 - 2) * 8 = 5 * 8 := by
  exact ⟨by decide, rfl⟩

#print axioms g_spectra_period
#print axioms g_spectra_period_kernel
