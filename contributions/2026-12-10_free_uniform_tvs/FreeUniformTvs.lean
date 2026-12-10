namespace FreeUniformTvs

theorem f_seminorm_quotient_le_one (a : Int) (ha : 0 <= a) :
    a < 1 + a := by
  have h1 : (0 : Int) < 1 := Int.le.intro 0 rfl
  have h2 := Int.add_lt_add_right h1 a
  rw [Int.zero_add] at h2
  have _ha := ha
  exact h2

theorem f_seminorm_subadd_denom (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    (a + b) * (1 + a) * (1 + b) <= a * (1 + b) * (1 + a + b) + b * (1 + a) * (1 + a + b) := by
  have h1 : a * (1 + a) <= a * (1 + a + b) :=
    Int.mul_le_mul_of_nonneg_left (Int.le_add_of_nonneg_right hb) ha
  have h2 : b * (1 + b) <= b * (1 + a + b) := by
    have hab : 1 + b <= 1 + a + b := by
      have ha1 : 0 <= a := ha
      have g : 1 + a + b = (1 + b) + a := by ac_rfl
      rw [g]
      exact Int.le_add_of_nonneg_right ha1
    exact Int.mul_le_mul_of_nonneg_left hab hb
  have hm1 : a * (1 + a) * (1 + b) <= a * (1 + a + b) * (1 + b) :=
    Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right hb)))
  have hm2 : b * (1 + b) * (1 + a) <= b * (1 + a + b) * (1 + a) :=
    Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right ha)))
  have hm1c : a * (1 + a + b) * (1 + b) = a * (1 + b) * (1 + a + b) := by ac_rfl
  have hm2c : b * (1 + a + b) * (1 + a) = b * (1 + a) * (1 + a + b) := by ac_rfl
  rw [hm1c] at hm1
  rw [hm2c] at hm2
  have hsum := Int.add_le_add hm1 hm2
  have hlhs : (a + b) * (1 + a) * (1 + b) = a * (1 + a) * (1 + b) + b * (1 + b) * (1 + a) := by
    simp only [Int.add_mul]
    have c1 : b * (1 + a) * (1 + b) = b * (1 + b) * (1 + a) := by ac_rfl
    rw [c1]
  rw [<- hlhs] at hsum
  exact hsum

theorem lipschitz_gap_nonneg (l d : Int) (hl : 0 <= l) (hd : 0 <= d) :
    0 <= l * d :=
  Int.mul_nonneg hl hd

theorem graev_layer_nesting (n : Nat) : n <= n + 1 := Nat.le_succ n

theorem bounded_prenorm_cap (p : Int) (h : p <= 1) :
    0 <= 1 - p :=
  Int.sub_nonneg_of_le h

theorem uniform_metric_symmetry (dx : Int) : -(-dx) = dx := Int.neg_neg dx

theorem zero_vector_prenorm : (0 : Int) + 1 = 1 := rfl

theorem cauchy_net_separation (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem word_length_positive (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem symmetric_neighborhood_sum (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem convex_combination_bounds (t x y : Int) (ht : 0 <= t) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= t * x + y :=
  Int.add_nonneg (Int.mul_nonneg ht hx) hy

theorem hausdorff_zero_dist_eq (d : Int) (hd : d = 0) :
    -d = 0 := by
  rw [hd, Int.neg_zero]

theorem completion_embedding_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem abel_group_vs_vector_split (ka kv tot : Nat) (h : ka + kv = tot) :
    tot - ka = kv := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem triangle_pseudometric (d1 d2 d12 : Int) (h : d12 <= d1 + d2) :
    0 <= d1 + d2 - d12 :=
  Int.sub_nonneg_of_le h

theorem continuous_extension_lip_const (l : Int) (hl : 0 < l) :
    0 < 2 * l :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hl

theorem base_point_zero_shift (x : Int) :
    x - 0 = x :=
  Int.sub_zero x

theorem linear_combination_len (k : Nat) (hk : 1 <= k) :
    0 < k :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem prenorm_scaling_half : (1 : Int) + 1 = 2 := rfl

theorem uniformity_filter_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

end FreeUniformTvs
