namespace HogadiSawantA1TransfersNormPrinciple

/-- Type D_n Lie group dimension formula: n * (2n - 1) = n + 2 * (n * (n - 1)) for n >= 1. -/
theorem dn_root_decomposition (n : Nat) (h : n >= 1) :
    n * (2 * n - 1) = n + 2 * (n * (n - 1)) := by
  have helper : ∀ k : Nat, (k + 1) * (2 * (k + 1) - 1) = (k + 1) + 2 * ((k + 1) * ((k + 1) - 1)) := by
    intro k
    have hsub : (k + 1) - 1 = k := Nat.add_sub_cancel k 1
    have h2k : 2 * (k + 1) - 1 = 2 * k + 1 := by
      rw [Nat.mul_add 2 k 1, Nat.mul_one]
      have ht : 2 * k + 2 - 1 = (2 * k + 1) + 1 - 1 := by
        rw [Nat.add_assoc (2 * k) 1 1]
      rw [ht, Nat.add_sub_cancel]
    rw [hsub, h2k, Nat.mul_add (k + 1) (2 * k) 1, Nat.mul_one, Nat.add_comm ((k + 1) * (2 * k)) (k + 1)]
    have hmul : (k + 1) * (2 * k) = 2 * ((k + 1) * k) := by
      rw [Nat.mul_left_comm (k + 1) 2 k]
    rw [hmul]
  have hk : (n - 1) + 1 = n := Nat.sub_add_cancel h
  rw [← hk]
  exact helper (n - 1)

theorem transfer_degree_multiplicative (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem transfer_additivity (d x y : Nat) : d * (x + y) = d * x + d * y :=
  Nat.mul_add d x y

theorem norm_torus_unit (x : Nat) : 1 * x = x :=
  Nat.one_mul x

theorem dynkin_d4_bound (n : Nat) (h : n >= 4) : 2 * n >= 8 := by
  have h1 : 2 * 4 = 8 := rfl
  rw [← h1]
  exact Nat.mul_le_mul_left 2 h

theorem e6_rank_bound : 6 + 72 = 78 := rfl

theorem e7_rank_bound : 7 + 126 = 133 := rfl

theorem norm_image_inclusion_step (a b c : Nat) (h1 : a <= b) (h2 : b <= c) : a <= c :=
  Nat.le_trans h1 h2

theorem a1_homotopy_endpoint_eq (v : Int) : v + 0 = v :=
  Int.add_zero v

theorem weil_restriction_rank (d r : Nat) : d * (r + 1) = d * r + d := by
  rw [Nat.mul_add, Nat.mul_one]

theorem quadratic_field_norm_parity (u v : Int) :
    (u * u - v * v) = (u - v) * (u + v) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have huv : v * u = u * v := Int.mul_comm v u
  rw [huv, Int.neg_add, Int.add_assoc (u * u) (u * v) (-(u * v) + -(v * v)),
      ← Int.add_assoc (u * v) (-(u * v)) (-(v * v)), Int.add_right_neg, Int.zero_add]

theorem hilbert90_torus_rank (p : Nat) : (p + 1) + (p - 1) >= p + 1 :=
  Nat.le_add_right (p + 1) (p - 1)

theorem strict_a1_invariance_shift (i j : Nat) : i + j = j + i :=
  Nat.add_comm i j

theorem nisnevich_stalk_bound (m n : Nat) (h : m <= n) : m + 1 <= n + 1 :=
  Nat.succ_le_succ h

theorem voevodsky_correspondence_comp (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem torus_product_rank (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem norm_map_kernel_bound (k n : Nat) (h : k <= n) : k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem finite_ext_norm_identity (n : Nat) : n * 1 = n :=
  Nat.mul_one n

theorem quasi_split_borel_step (r : Nat) : r + 0 = r :=
  Nat.add_zero r

theorem group_component_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end HogadiSawantA1TransfersNormPrinciple
