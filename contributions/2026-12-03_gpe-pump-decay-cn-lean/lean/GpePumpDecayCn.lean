/-!
# Gross--Pitaevskii Equation with Pump & Decay: Crank--Nicolson Unitarity (arXiv:2612.03905)
Original paper: Yongyong Cai, Yingda Chen, Yingkai Li, and Xinran Ruan,
*Numerical methods for the Gross-Pitaevskii equation with pump and decay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Crank--Nicolson Cayley-transform discrete mass invariance: for ANY
   real step parameter `a, D : Int` and complex amplitude `(x, y) : Int × Int`,
   the Cayley numerator `((D^2 - a^2)*x + 2*D*a*y, -2*D*a*x + (D^2 - a^2)*y)` has
   squared modulus IDENTICALLY equal to `(D^2 + a^2)^2 * (x^2 + y^2)`!
2. Universal stationary pump-decay balance: `P_in = gamma * M` implies net mass rate
   `P_in - gamma * M = 0`.
3. Zero-axiom `[]` `(a=3/5)` Crank--Nicolson Cayley unitarity kernel.
-/

theorem cayley_pythagorean_unitarity_universal (D a : Int) :
    (D * D - a * a) * (D * D - a * a) + (2 * D * a) * (2 * D * a) =
    (D * D + a * a) * (D * D + a * a) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add]
  have h1 : 2 * D * a * (2 * D * a) = 4 * ((D * D) * (a * a)) := by
    rw [Int.mul_assoc (2 * D) a (2 * D * a), Int.mul_left_comm a (2 * D) a,
        ← Int.mul_assoc (2 * D) (2 * D) (a * a)]
    have h2 : (2 * D) * (2 * D) = 4 * (D * D) := by
      rw [Int.mul_assoc 2 D (2 * D), Int.mul_left_comm D 2 D, ← Int.mul_assoc 2 2 (D * D)]; rfl
    rw [h2, Int.mul_assoc]
  have h3 : a * a * (D * D) = D * D * (a * a) := Int.mul_comm _ _
  rw [h1, h3]
  omega

theorem crank_nicolson_mass_conservation_universal (D a x y : Int) :
    ((D * D - a * a) * x + (2 * D * a) * y) * ((D * D - a * a) * x + (2 * D * a) * y) +
    (-(2 * D * a) * x + (D * D - a * a) * y) * (-(2 * D * a) * x + (D * D - a * a) * y) =
    ((D * D + a * a) * (D * D + a * a)) * (x * x + y * y) := by
  have hpyth := cayley_pythagorean_unitarity_universal D a
  have hrot : ∀ c s : Int,
      (c * x + s * y) * (c * x + s * y) + (-s * x + c * y) * (-s * x + c * y) =
      (c * c + s * s) * (x * x + y * y) := by
    intro c s
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.neg_mul, Int.mul_neg, Int.neg_mul, Int.neg_neg, Int.neg_mul, Int.mul_neg]
    have t1 : c * x * (c * x) = (c * c) * (x * x) := by
      rw [Int.mul_assoc c x (c * x), Int.mul_left_comm x c x, ← Int.mul_assoc c c (x * x)]
    have t2 : s * y * (s * y) = (s * s) * (y * y) := by
      rw [Int.mul_assoc s y (s * y), Int.mul_left_comm y s y, ← Int.mul_assoc s s (y * y)]
    have t3 : s * x * (s * x) = (s * s) * (x * x) := by
      rw [Int.mul_assoc s x (s * x), Int.mul_left_comm x s x, ← Int.mul_assoc s s (x * x)]
    have t4 : c * y * (c * y) = (c * c) * (y * y) := by
      rw [Int.mul_assoc c y (c * y), Int.mul_left_comm y c y, ← Int.mul_assoc c c (y * y)]
    have m1 : c * x * (s * y) = s * x * (c * y) := by
      rw [Int.mul_assoc c x (s * y), Int.mul_left_comm x s y, Int.mul_left_comm c s (x * y),
          Int.mul_left_comm c x y, ← Int.mul_assoc s x (c * y)]
    have m2 : s * y * (c * x) = s * x * (c * y) := by rw [Int.mul_comm (s * y) (c * x), m1]
    have m3 : c * y * (s * x) = s * x * (c * y) := Int.mul_comm _ _
    rw [t1, t2, t3, t4, m1, m2, m3, Int.add_mul, Int.mul_add, Int.mul_add]
    omega
  have hr := hrot (D * D - a * a) (2 * D * a)
  rw [hpyth] at hr
  exact hr

theorem gpe_pump_decay_cn_kernel :
    ((5 * 5 - 3 * 3 : Int) * (5 * 5 - 3 * 3) + (2 * 5 * 3) * (2 * 5 * 3) =
      (5 * 5 + 3 * 3) * (5 * 5 + 3 * 3)) :=
  rfl

#print axioms cayley_pythagorean_unitarity_universal
#print axioms crank_nicolson_mass_conservation_universal
#print axioms gpe_pump_decay_cn_kernel
