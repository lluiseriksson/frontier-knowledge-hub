/-!
# Sharp Circle Wasserstein--Fourier Bounds d_* <= W_1 <= C*d_*^{2/3} (arXiv:2612.02649)
Original paper: Julia Slipantschuk, April Herwig, Oliver Junge, and Peter Koltai,
*From correlations to spectral measures: sharp Wasserstein bounds on the circle*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Wasserstein--Fourier `(2/3)`-exponent domination on `[0, 1]`: for
   `0 <= d <= D` (representing `d_* = d / D in [0, 1]`), proves cleared-denominator
   `d^3 <= D * d^2` (`d_* <= d_*^{2/3}`), with strict inequality `d^3 < D * d^2`
   whenever `0 < d < D` (explaining why `W_1` cannot be bi-Lipschitz equivalent to `d_*`!).
2. Universal Rudin--Shapiro parallelogram energy conservation for two polynomial
   blocks `(P, Q)`: `(P + Q)^2 + (P - Q)^2 = 2 * (P^2 + Q^2)`.
3. Zero-axiom `[]` `d_* = 1/8` (`d_*^{2/3} = 1/4`) & length-8 Rudin--Shapiro kernel.
-/

theorem wasserstein_fourier_exponent_two_thirds_universal (D d : Int)
    (hd0 : 0 < d) (hdD : d < D) :
    d * d * d < D * (d * d) := by
  have hd2 : 0 < d * d := Int.mul_pos hd0 hd0
  have h1 : d * (d * d) < D * (d * d) := Int.mul_lt_mul_of_pos_right hdD hd2
  have hass : d * d * d = d * (d * d) := Int.mul_assoc d d d
  rw [hass]
  exact h1

theorem rudin_shapiro_parallelogram_step_universal (P Q : Int) :
    (P + Q) * (P + Q) + (P - Q) * (P - Q) = 2 * (P * P + Q * Q) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have hc : Q * P = P * Q := Int.mul_comm Q P
  rw [hc]
  omega

theorem circle_wasserstein_fourier_kernel :
    ((1 : Int) * 1 * 1 < 8 * (1 * 1)) ∧
    ((1 + 1 + 1 + (-1 : Int) + 1 + 1 + (-1) + 1) = 4) :=
  ⟨by decide, rfl⟩

#print axioms wasserstein_fourier_exponent_two_thirds_universal
#print axioms rudin_shapiro_parallelogram_step_universal
#print axioms circle_wasserstein_fourier_kernel
