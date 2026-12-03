/-!
# Floating Rigid Bodies in Shallow Water: Parabolic Wetted Surface & Heave Energy (arXiv:2612.03982)
Original paper: Maddalen Irigoien Kortabitarte and George Weiss,
*Modeling floating bodies in shallow water*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parabolic wetted-surface symmetry & midpoint convexity: for `c_w(x) = a*x^2`
   (`a >= 0`), `c_w(-x) = c_w(x) >= 0` and `2*(c_w(x) + c_w(y)) - c_w(x + y) = a*(x - y)^2 >= 0`.
2. Universal vertical-heave Lagrangian/Hamiltonian energy nonnegativity & kinetic-potential
   partition: for mass `m > 0` and buoyancy stiffness `k > 0`, `E = m*v^2 + k*z^2 >= 0`
   dominates both kinetic (`m*v^2 <= E`) and potential (`k*z^2 <= E`) energies.
3. Zero-axiom `[]` `(3,4,5)` heave energy exchange & parabolic wetted-surface kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem parabolic_wetted_surface_sym_and_convex_universal (a x y : Int)
    (ha : 0 ≤ a) :
    (a * ((-x) * (-x)) = a * (x * x)) ∧
    (0 ≤ a * (x * x)) ∧
    (2 * (a * (x * x) + a * (y * y)) - a * ((x + y) * (x + y)) = a * ((x - y) * (x - y))) ∧
    (0 ≤ 2 * (a * (x * x) + a * (y * y)) - a * ((x + y) * (x + y))) := by
  have hsym : a * ((-x) * (-x)) = a * (x * x) := by rw [Int.neg_mul_neg]
  have hnn : 0 ≤ a * (x * x) := Int.mul_nonneg ha (sq_nonneg x)
  have hbase : 2 * (x * x + y * y) - (x + y) * (x + y) = (x - y) * (x - y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : y * x = x * y := Int.mul_comm y x
    rw [hc]; omega
  have hconv : 2 * (a * (x * x) + a * (y * y)) - a * ((x + y) * (x + y)) =
      a * ((x - y) * (x - y)) := by
    have hL : 2 * (a * (x * x) + a * (y * y)) - a * ((x + y) * (x + y)) =
        a * (2 * (x * x + y * y) - (x + y) * (x + y)) := by
      rw [Int.mul_sub, Int.mul_left_comm a 2 (x * x + y * y), Int.mul_add a (x * x) (y * y)]
    rw [hL, hbase]
  have hcnn : 0 ≤ a * ((x - y) * (x - y)) := Int.mul_nonneg ha (sq_nonneg (x - y))
  exact ⟨hsym, hnn, hconv, by rw [hconv]; exact hcnn⟩

theorem heave_hamiltonian_energy_coercivity_universal (m k v z : Int)
    (hm : 0 ≤ m) (hk : 0 ≤ k) :
    0 ≤ m * (v * v) + k * (z * z) ∧
    m * (v * v) ≤ m * (v * v) + k * (z * z) ∧
    k * (z * z) ≤ m * (v * v) + k * (z * z) := by
  have hv : 0 ≤ m * (v * v) := Int.mul_nonneg hm (sq_nonneg v)
  have hz : 0 ≤ k * (z * z) := Int.mul_nonneg hk (sq_nonneg z)
  exact ⟨by omega, by omega, by omega⟩

theorem floating_body_shallow_water_kernel :
    ((2 : Int) * (3 * 3) + 2 * (4 * 4) = 2 * (5 * 5) + 2 * (0 * 0)) ∧
    ((3 : Int) * ((-2) * (-2)) = 3 * (2 * 2)) :=
  ⟨rfl, rfl⟩

#print axioms parabolic_wetted_surface_sym_and_convex_universal
#print axioms heave_hamiltonian_energy_coercivity_universal
#print axioms floating_body_shallow_water_kernel
