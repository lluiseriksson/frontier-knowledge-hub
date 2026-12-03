/-!
# Explicitly Correlated Gaussian (ECG) Product Theorem for 1D Hydrogen Chains (arXiv:2612.00444)
Original paper: Paul Spang and Kalman Varga,
*Explicitly correlated Gaussian approach to the one-dimensional hydrogen chain: pairing, correlation, and the crossover from free-electron-like to Mott-like behavior*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-denominator Gaussian Product Theorem exponent identity:
   for EVERY exponents `a, b : Int`, centers `r1, r2 : Int`, and coordinate `x : Int`, proves
   `(a + b) * (a * (x - r1)^2 + b * (x - r2)^2) = ((a + b) * x - (a * r1 + b * r2))^2 + (a * b) * (r1 - r2)^2`!
   (Exact algebraic foundation of all two-center ECG overlap & kinetic-energy matrix elements!)
2. Zero-axiom `[]` `(a=1, b=2, r1=0, r2=3, x=2 -> LHS = 18 = RHS)` kernel.
-/

theorem gaussian_product_exponent_identity_universal (a b r1 r2 x : Int) :
    (a + b) * (a * ((x - r1) * (x - r1)) + b * ((x - r2) * (x - r2))) =
      ((a + b) * x - (a * r1 + b * r2)) * ((a + b) * x - (a * r1 + b * r2)) +
      (a * b) * ((r1 - r2) * (r1 - r2)) := by
  have hrew : (a + b) * x - (a * r1 + b * r2) = a * (x - r1) + b * (x - r2) := by
    simp only [Int.add_mul, Int.mul_sub]; omega
  rw [hrew]
  -- Now prove (a+b)*(a*u^2 + b*v^2) = (a*u + b*v)^2 + a*b*(u - v)^2 where u = x - r1, v = x - r2,
  -- noting (r1 - r2)^2 = (v - u)^2 = (u - v)^2!
  have huv : (r1 - r2) * (r1 - r2) = ((x - r1) - (x - r2)) * ((x - r1) - (x - r2)) := by
    have h1 : (x - r1) - (x - r2) = -(r1 - r2) := by omega
    rw [h1, Int.neg_mul_neg]
  rw [huv]
  generalize hu : x - r1 = u
  generalize hv : x - r2 = v
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have h1 : (a * u) * (a * u) = a * (a * (u * u)) := by
    rw [Int.mul_assoc a u (a * u), Int.mul_left_comm u a u]
  have h2 : (b * v) * (b * v) = b * (b * (v * v)) := by
    rw [Int.mul_assoc b v (b * v), Int.mul_left_comm v b v]
  have h3 : (a * b) * (u * u) = b * (a * (u * u)) := by
    rw [Int.mul_comm a b, Int.mul_assoc b a (u * u)]
  have h4 : (a * b) * (v * v) = a * (b * (v * v)) := Int.mul_assoc a b (v * v)
  have h5 : (a * u) * (b * v) = (a * b) * (u * v) := by
    rw [Int.mul_assoc a u (b * v), Int.mul_left_comm u b v, ← Int.mul_assoc a b (u * v)]
  have h6 : (b * v) * (a * u) = (a * b) * (u * v) := by
    rw [Int.mul_comm (b * v) (a * u), h5]
  have h7 : v * u = u * v := Int.mul_comm v u
  rw [h1, h2, h3, h4, h5, h6, h7]
  omega

theorem ecg_hchain_gpt_kernel :
    (((1 + 2) * (1 * ((2 - 0) * (2 - 0)) + 2 * ((2 - 3) * (2 - 3))) : Int) =
      ((1 + 2) * 2 - (1 * 0 + 2 * 3)) * ((1 + 2) * 2 - (1 * 0 + 2 * 3)) +
      (1 * 2) * ((0 - 3) * (0 - 3))) :=
  rfl

#print axioms gaussian_product_exponent_identity_universal
#print axioms ecg_hchain_gpt_kernel
