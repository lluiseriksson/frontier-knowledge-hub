namespace ModifiedTodaBihamiltonianHierarchy

/-- Bilinear Lie/Poisson bracket value `(a * d - b * c)` on 2-component flows. -/
def poisson2 (a b c d : Int) : Int := a * d - b * c

/-- Trace of a 2x2 matrix `[a, b; c, d]`. -/
def tr2 (a d : Int) : Int := a + d

theorem commutator_antisymm_scalar (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem commutator_zero_trace2 (a b c d x y z w : Int) :
    (a * x + b * z - (x * a + y * c)) + (c * y + d * w - (z * b + w * d)) = 0 := by
  rw [Int.mul_comm x a, Int.mul_comm w d, Int.mul_comm b z, Int.mul_comm c y]
  rw [Int.sub_eq_add_neg (a := a * x + z * b) (b := a * x + y * c)]
  rw [Int.sub_eq_add_neg (a := y * c + d * w) (b := z * b + d * w)]
  rw [Int.neg_add (a := a * x) (b := y * c), Int.neg_add (a := z * b) (b := d * w)]
  -- Cancel a*x and d*w cleanly, leaving (z*b + -y*c) + (y*c + -z*b) = 0
  rw [Int.add_assoc (a * x) (z * b) (-(a * x) + -(y * c))]
  rw [Int.add_comm (-(a * x)) (-(y * c)), ← Int.add_assoc (z * b) (-(y * c)) (-(a * x))]
  rw [Int.add_comm (z * b + -(y * c)) (-(a * x))]
  rw [← Int.add_assoc (a * x) (-(a * x)) (z * b + -(y * c)), Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc (y * c) (d * w) (-(z * b) + -(d * w))]
  rw [← Int.add_assoc (d * w) (-(z * b)) (-(d * w)), Int.add_comm (d * w) (-(z * b))]
  rw [Int.add_assoc (-(z * b)) (d * w) (-(d * w)), Int.add_right_neg, Int.add_zero]
  rw [Int.add_assoc (z * b) (-(y * c)) (y * c + -(z * b))]
  rw [← Int.add_assoc (-(y * c)) (y * c) (-(z * b)), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg (z * b)

theorem poisson2_antisymm (a b c d : Int) : poisson2 c d a b = -poisson2 a b c d := by
  dsimp [poisson2]
  rw [Int.mul_comm c b, Int.mul_comm d a]
  rw [Int.sub_eq_add_neg (a := a * d) (b := b * c)]
  rw [Int.neg_add (a := a * d) (b := -(b * c)), Int.neg_neg]
  rw [Int.add_comm (-(a * d)) (b * c), ← Int.sub_eq_add_neg (a := b * c) (b := a * d)]

theorem poisson2_self_zero (a b : Int) : poisson2 a b a b = 0 := by
  dsimp [poisson2]
  rw [Int.mul_comm b a, Int.sub_self]

theorem splitting_sum_id (ap am : Int) : (ap + am) - am = ap :=
  Int.add_sub_cancel ap am

theorem modified_yb_sign_sq : (-1 : Int) * (-1) = 1 := rfl

theorem r_matrix_decomp_equal {a1 s1 a2 s2 : Int} (h : a1 + s1 = a2 + s2) :
    (a1 + s1) - (a2 + s2) = 0 := by
  rw [h, Int.sub_self]

theorem skew_adjoint_diag_zero {x : Int} (h : -x = x) : x + x = 0 := by
  have h0 := Int.add_right_neg x
  rw [h] at h0
  exact h0

theorem bihamiltonian_compatibility_zero (b1 b2 : Int) (h1 : b1 = 0) (h2 : b2 = 0) :
    b1 + b2 = 0 := by
  rw [h1, h2, Int.add_zero]

theorem bigraded_shift_index (k N : Nat) : k + N = N + k := Nat.add_comm k N

theorem jacobi_cyclic_sum_zero (a b c : Int) :
    (a - b) + (b - c) + (c - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := c),
      Int.sub_eq_add_neg (a := c) (b := a)]
  rw [Int.add_assoc a (-b) (b + -c), ← Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]
  rw [Int.add_assoc a (-c) (c + -a), ← Int.add_assoc (-c) c (-a), Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg a

theorem lax_flow_hamiltonian_deg (m k : Nat) : m * k + k = (m + 1) * k := by
  rw [Nat.add_mul, Nat.one_mul]

theorem conjugate_transpose_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem symm_part_adj_match {s1 s2 : Int} (h : s1 = s2) : s1 - s2 = 0 := by
  rw [h, Int.sub_self]

theorem strict_upper_nilpotent_step (n : Nat) (hn : 1 <= n) : n - 1 < n := by
  have h1 := Nat.sub_add_cancel hn
  have hlt : n - 1 < (n - 1) + 1 := Nat.lt_succ_self (n - 1)
  rw [h1] at hlt
  exact hlt

theorem toda_diagonal_trace_add (a d x y : Int) : tr2 a d + tr2 x y = tr2 (a + x) (d + y) := by
  dsimp [tr2]
  rw [Int.add_assoc a d (x + y), ← Int.add_assoc d x y, Int.add_comm d x]
  rw [Int.add_assoc x d y, ← Int.add_assoc a x (d + y)]

theorem logarithmic_flow_order (k : Nat) : k + 1 = 1 + k := Nat.add_comm k 1

theorem tau_function_bilinear_scale (c p1 p2 : Int) : c * (p1 + p2) = c * p1 + c * p2 :=
  Int.mul_add c p1 p2

theorem poisson_tensor_linear_scale (lam f g : Int) : lam * (f - g) = lam * f - lam * g :=
  Int.mul_sub lam f g

theorem integrable_conserved_charge_gap {i1 i2 : Int} (h : i1 = i2) : i1 - i2 = 0 := by
  rw [h, Int.sub_self]

end ModifiedTodaBihamiltonianHierarchy
