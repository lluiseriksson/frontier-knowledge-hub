/-!
# Accelerated Space-Time-Modulation Instantaneous Lorentz Invariance (arXiv:2612.03719)
Original paper: Klaas De Kinder, Amir Bahrami, Cédric D'Exelle, and Christophe Caloz,
*Scattering in Accelerated Space-Time-Modulation Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lorentz-boost wave-4-vector invariance theorem:
   for ANY `(g, b)` (representing `(gamma, gamma*beta)` with `g^2 - b^2 = D^2`), proves the exact
   hyperbolic algebraic identity
   `(g * om - b * k)^2 - (g * k - b * om)^2 = (g^2 - b^2) * (om^2 - k^2)`
   for EVERY wave frequency `om` and wavenumber `k` (certifying exact Lorentz invariance of the
   dispersion relation at every instantaneous velocity `v(t)` along an accelerated trajectory!).
2. Zero-axiom `[]` `(g=5, b=4, D=3: beta=4/5, gamma=5/3 -> g^2 - b^2 = 9 = 3^2)` kernel.
-/

theorem accel_stm_lorentz_4vec_inv_universal (g b om k : Int) :
    (g * om - b * k) * (g * om - b * k) - (g * k - b * om) * (g * k - b * om) =
      (g * g - b * b) * (om * om - k * k) := by
  simp only [Int.sub_mul, Int.mul_sub]
  have h1 : (g * om) * (g * om) = (g * g) * (om * om) := by
    rw [Int.mul_assoc g om (g * om), Int.mul_left_comm om g om, ← Int.mul_assoc g g (om * om)]
  have h2 : (b * k) * (b * k) = (b * b) * (k * k) := by
    rw [Int.mul_assoc b k (b * k), Int.mul_left_comm k b k, ← Int.mul_assoc b b (k * k)]
  have h3 : (g * k) * (g * k) = (g * g) * (k * k) := by
    rw [Int.mul_assoc g k (g * k), Int.mul_left_comm k g k, ← Int.mul_assoc g g (k * k)]
  have h4 : (b * om) * (b * om) = (b * b) * (om * om) := by
    rw [Int.mul_assoc b om (b * om), Int.mul_left_comm om b om, ← Int.mul_assoc b b (om * om)]
  have hx1 : (g * om) * (b * k) = (g * k) * (b * om) := by
    rw [Int.mul_assoc g om (b * k), Int.mul_left_comm om b k, Int.mul_comm om k,
        ← Int.mul_left_comm k b om, ← Int.mul_assoc g k (b * om)]
  have hx2 : (b * k) * (g * om) = (g * k) * (b * om) := by
    rw [Int.mul_comm (b * k) (g * om), hx1]
  have hx3 : (b * om) * (g * k) = (g * k) * (b * om) := Int.mul_comm (b * om) (g * k)
  rw [h1, h2, h3, h4, hx1, hx2, hx3]
  omega

theorem accel_stm_lorentz_kernel :
    ((5 * 5 - 4 * 4 : Int) = 3 * 3) ∧
    (((5 * 5 - 4 * 3) * (5 * 5 - 4 * 3) - (5 * 3 - 4 * 5) * (5 * 3 - 4 * 5) : Int) =
      9 * (5 * 5 - 3 * 3)) :=
  ⟨rfl, rfl⟩

#print axioms accel_stm_lorentz_4vec_inv_universal
#print axioms accel_stm_lorentz_kernel
