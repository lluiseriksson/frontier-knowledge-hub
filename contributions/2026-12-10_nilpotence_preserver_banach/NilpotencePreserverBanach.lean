namespace NilpotencePreserverBanach

theorem center_nilpotent_zero_square (c : Int) (h : c * c = 0) :
    c = 0 :=
  match Int.mul_eq_zero.mp h with
  | Or.inl h1 => h1
  | Or.inr h2 => h2

theorem commutator_power_vanishes (a : Int) :
    (a * a) * a - a * (a * a) = 0 := by
  rw [Int.mul_comm (a * a) a, Int.sub_self]

theorem trace_zero_det_zero_sq (a b c d : Int)
    (htr : a + d = 0) (hdet : a * d - b * c = 0) :
    a * a + b * c = 0 := by
  have ha : -a + a = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have hd : d = -a := by
    have h1 : d = (-a + a) + d := by rw [ha, Int.zero_add]
    rw [Int.add_assoc, htr, Int.add_zero] at h1
    exact h1
  have hbc : b * c = a * d := by
    have hsub := congrArg (fun x => x + b * c) hdet
    rw [Int.sub_add_cancel, Int.zero_add] at hsub
    exact hsub.symm
  rw [hbc, hd, Int.mul_neg, ← Int.sub_eq_add_neg, Int.sub_self]

theorem jordan_conjugation_trace_inv (a b d : Int) :
    a + (b + d) - b = a + d := by
  have heq : a + (b + d) = (a + d) + b := by ac_rfl
  rw [heq, Int.add_sub_cancel]

theorem strict_upper_nilpotent_prod (x y : Int) :
    (0 : Int) * y + x * 0 = 0 := by
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem nilpotent_sum_invariant (n1 n2 : Int) (h1 : n1 = 0) (h2 : n2 = 0) :
    n1 + n2 = 0 := by
  rw [h1, h2, Int.add_zero]

theorem radical_kernel_trivial (k : Int) (h : k = 0) :
    0 <= k := by
  rw [h]
  exact Int.le_refl 0

theorem skew_symmetric_comm_diag (a b : Int) :
    a * b - b * a = 0 := by
  rw [Int.mul_comm, Int.sub_self]

theorem biderivation_symm_swap (x y u v : Int) :
    x * u * (y * v) = y * v * (x * u) :=
  Int.mul_comm (x * u) (y * v)

theorem semisimple_center_intersection : (0 : Int) * 0 = 0 := rfl

theorem matrix_dim_sq_pos (n : Nat) :
    0 < (n + 1) * (n + 1) :=
  Nat.mul_pos (Nat.succ_pos n) (Nat.succ_pos n)

theorem surjection_rank_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem nilpotency_index_bound (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem banach_norm_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem preserver_linearity_add (a b c : Int) :
    c * (a + b) = c * a + c * b :=
  Int.mul_add c a b

theorem similarity_det_inv (a b c d : Int) :
    (a * d - b * c) - (d * a - c * b) = 0 := by
  rw [Int.mul_comm d a, Int.mul_comm c b, Int.sub_self]

theorem cone_membership_scale (k x : Int) (hk : 0 <= k) (hx : 0 <= x) :
    0 <= k * x :=
  Int.mul_nonneg hk hx

theorem continuous_norm_ratio (c x y : Int) (hc : 0 <= c) (h : x <= y) :
    c * x <= c * y :=
  Int.mul_le_mul_of_nonneg_left h hc

theorem ideal_quotient_zero (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem dense_span_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

end NilpotencePreserverBanach
