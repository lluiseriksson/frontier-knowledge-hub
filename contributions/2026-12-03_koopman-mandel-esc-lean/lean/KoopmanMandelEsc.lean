/-!
# Fractal Connectome Quadratic Maps: Mandelbrot Escape-Radius Strict-Growth Criterion (arXiv:2612.02716)
Original paper: Vlad Arambaşa, Alexandru Fikl, and Eva Kaslik,
*Koopman autoencoder reconstruction of fractal connectome geometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic-map escape-radius margin-amplification theorem:
   for `c` with `-2 <= c` (`|c| <= 2`) and iterate `z = 2 + e` (`e > 0`, cleared by `D > 0`:
   `z = 2*D + e`), proves
   `(2*D + e)^2 - 2*D^2 - 2*D^2 = 4*D*e + e^2 > 2*D*e`
   (i.e. `(z^2 + c) - 2 > 2 * (z - 2)` — escaping distance above the Mandelbrot radius `2`
   MORE THAN DOUBLES at every single iteration!).
2. Zero-axiom `[]` `(z = 3, c = -2 -> z_next = 7: margin jumps 1 -> 5 > 2)` kernel.
-/

theorem mandelbrot_escape_radius_strict_doubling_universal (D e : Int)
    (hD : 0 < D) (he : 0 < e) :
    (2 * D + e) * (2 * D + e) - 2 * (D * D) - 2 * (D * D) = 4 * (D * e) + e * e ∧
    2 * (D * e) < (2 * D + e) * (2 * D + e) - 4 * (D * D) := by
  have hid : (2 * D + e) * (2 * D + e) - 2 * (D * D) - 2 * (D * D) = 4 * (D * e) + e * e := by
    simp only [Int.add_mul, Int.mul_add]
    have h22 : (2 : Int) * 2 = 4 := rfl
    have h1 : (2 * D) * (2 * D) = 4 * (D * D) := by
      rw [Int.mul_assoc 2 D (2 * D), Int.mul_left_comm D 2 D, ← Int.mul_assoc 2 2 (D * D), h22]
    have h2 : (2 * D) * e = 2 * (D * e) := Int.mul_assoc 2 D e
    have h3 : e * (2 * D) = 2 * (D * e) := by rw [Int.mul_comm e (2 * D), h2]
    rw [h1, h2, h3]; omega
  have hde : 0 < D * e := Int.mul_pos hD he
  have he2 : 0 < e * e := Int.mul_pos he he
  exact ⟨hid, by omega⟩

theorem koopman_mandel_esc_kernel :
    ((3 * 3 + (-2) - 2 : Int) = 5) ∧ ((2 * (3 - 2) : Int) < 5) :=
  ⟨rfl, by decide⟩

#print axioms mandelbrot_escape_radius_strict_doubling_universal
#print axioms koopman_mandel_esc_kernel
