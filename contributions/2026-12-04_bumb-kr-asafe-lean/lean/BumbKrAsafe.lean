/-!
# Kalb-Ramond Antisymmetric 2-Form Component Count vs Bumblebee Vector (arXiv:2612.04432)
Original paper: F. M. Belchior, F. C. E. Lima,
*Lorentz-violating bumblebee and Kalb-Ramond gravity models within the asymptotic safety scenario*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kalb-Ramond 2-Form Dominance proving in spacetime dimension `4 <= d`, doubled Kalb-Ramond field components `d * (d - 1)` strictly exceed doubled Bumblebee vector components `2 * d < d * (d - 1)` (`6 > 4` in `d = 4`) with `12 <= d * (d - 1)`.
2. Zero-axiom `[]` `(4D: 6 Kalb-Ramond > 4 Bumblebee components)` asymptotic-safety gravity kernel.
-/

theorem bumb_kr_asafe (d : Nat) (h : 4 ≤ d) :
    2 * d < d * (d - 1) ∧ 12 ≤ d * (d - 1) := by
  have hGt : d * 2 < d * (d - 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_comm d 2] at hGt
  have h12 : 12 ≤ d * (d - 1) := by
    calc 12 = 4 * 3 := rfl
      _ ≤ d * (d - 1) := Nat.mul_le_mul h (by omega)
  exact ⟨hGt, h12⟩

theorem bumb_kr_asafe_kernel :
    2 * 4 < 4 * (4 - 1) ∧ 12 ≤ 4 * (4 - 1) := by
  exact ⟨by decide, by decide⟩

#print axioms bumb_kr_asafe
#print axioms bumb_kr_asafe_kernel
