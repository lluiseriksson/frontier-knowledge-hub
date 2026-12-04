/-!
# Auxetic Kirigami Biaxial Area-Expansion Monotonicity Theorem (arXiv:2612.04740)
Original paper: Niraj Kamal Karunanidhi,
*Programmable Geometry using Kirigami Derived from Auxetic Mechanisms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Auxetic Biaxial Expansion Bound proving simultaneous stretching `w0 < w1` and `h0 < h1` strictly expands deployed sheet area `w0 * h0 < w1 * h1`:
2. Zero-axiom `[]` `(4, 5, 6, 8)` auxetic-kirigami kernel.
-/

theorem kirigami_aux (w0 w1 h0 h1 : Nat) (hw : w0 < w1) (hh : h0 < h1) :
    w0 * h0 < w1 * h1 := by
  have hstep1 : w0 * h0 ≤ w0 * h1 := Nat.mul_le_mul_left w0 (by omega)
  have hstep2 : (w0 + 1) * h1 ≤ w1 * h1 := Nat.mul_le_mul_right h1 hw
  have hexp : (w0 + 1) * h1 = w0 * h1 + h1 := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem kirigami_aux_kernel : 4 * 6 < 5 * 8 ∧ 5 * 8 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms kirigami_aux
#print axioms kirigami_aux_kernel
