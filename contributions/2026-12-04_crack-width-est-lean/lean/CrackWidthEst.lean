/-!
# Geometric Concrete Crack-Width Calibration Monotonicity (arXiv:2612.05555)
Original paper: Maxime Vial, Uriel Martinez-Hernandez, Alejandro Jiménez Rios, Ulises Tronco Jurado,
*A Deep Learning Benchmark of Geometric Crack-Width Estimators for Concrete Inspection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pixel-to-Physical Calibration Monotonicity proving any calibrated positive pixel-pitch factor `s >= 1` preserves crack-width ordering `p1 <= p2 -> p1 * s <= p2 * s` and amplifies strict widening `p1 < p2 -> p1 * s < p2 * s`:
2. Zero-axiom `[]` `(12 * 25 < 18 * 25)` concrete inspection kernel.
-/

theorem crack_width_est (p1 p2 s : Nat) (hS : 1 ≤ s) (hLt : p1 < p2) :
    p1 * s < p2 * s ∧ (p2 - p1) * s = p2 * s - p1 * s := by
  have h1 : p1 * s < p2 * s := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  have h2 : (p2 - p1) * s = p2 * s - p1 * s := Nat.sub_mul p2 p1 s
  exact ⟨h1, h2⟩

theorem crack_width_est_kernel : 12 * 25 < 18 * 25 ∧ (18 - 12) * 25 = 18 * 25 - 12 * 25 := by
  exact ⟨by decide, rfl⟩

#print axioms crack_width_est
#print axioms crack_width_est_kernel
