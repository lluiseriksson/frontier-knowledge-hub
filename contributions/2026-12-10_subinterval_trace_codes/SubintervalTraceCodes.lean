namespace SubintervalTraceCodes

theorem disjoint_subinterval_gap (bi aNext : Int) (h : bi + 1 < aNext) :
    bi + 2 <= aNext := by
  have ht : (bi + 1) + 1 <= aNext := h
  rw [Int.add_assoc, show (1 : Int) + 1 = 2 by rfl] at ht
  exact ht

theorem subinterval_length_pos (a b : Int) (h : a <= b) :
    1 <= b - a + 1 := by
  have hs := Int.sub_nonneg_of_le h
  have ht := Int.add_le_add_right hs 1
  rw [Int.zero_add] at ht
  exact ht

theorem trace_half_space_split (e : Nat) :
    2 ^ e + 2 ^ e = 2 ^ (e + 1) := by
  rw [← Nat.mul_two, ← Nat.pow_succ]

theorem binomial_partition_nonempty (k m : Nat) (hk : 1 <= k) (hm : k <= m) :
    1 <= m :=
  Nat.le_trans hk hm

theorem subinterval_count_8_4_2 : (3 : Nat) * 10 = 30 := rfl

theorem cyclotomic_coset_sum (c1 c2 n : Nat) (h : c1 + c2 = n) :
    c2 + c1 = n := by
  rw [Nat.add_comm, h]

theorem gf16_trace_balanced : (8 : Nat) + 8 = 16 := rfl

theorem interval_endpoint_upper (b1 bt m : Int) (h1 : b1 <= bt) (h2 : bt <= m) :
    b1 <= m :=
  Int.le_trans h1 h2

theorem max_subinterval_t_bound_k (t k mk1 : Nat) (h : t <= k) :
    t + mk1 <= k + mk1 :=
  Nat.add_le_add_right h mk1

theorem codeword_length_pow_two_sub_one (e : Nat) :
    1 <= 2 ^ e :=
  Nat.one_le_pow e 2 (Nat.zero_lt_succ 1)

theorem vandermonde_slice_nonneg (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x * y :=
  Int.mul_nonneg hx hy

theorem spectral_band_width_nonneg (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem coset_exponent_divides (d q n : Nat) (h : d * q = n) (hq : 1 <= q) :
    d <= n := by
  rw [← h]
  calc
    d = d * 1 := (Nat.mul_one d).symm
    _ <= d * q := Nat.mul_le_mul_left d hq

theorem gf2_linearity_even (a b : Nat) (ha : a % 2 = 0) (hb : b % 2 = 0) :
    (a + b) % 2 = 0 := by
  rw [Nat.add_mod, ha, hb]

theorem trace_zero_kernel_dim (e : Nat) (he : 1 <= e) :
    (e - 1) + 1 = e :=
  Nat.sub_add_cancel he

theorem selection_cardinality_balance (k r m : Int) (h : k + r = m) :
    m - k = r := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem minimal_gap_between_runs (b a : Int) (h : b + 2 <= a) :
    b < a := by
  have hb : b < b + 2 := by
    have ht := Int.add_lt_add_left (Int.le.intro 1 rfl : (0 : Int) < 2) b
    rw [Int.add_zero] at ht
    exact ht
  exact Int.lt_of_lt_of_le hb h

theorem singleton_subinterval_len : (1 : Int) - 1 + 1 = 1 := rfl

theorem degree_bound_add_comm (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem zero_codeword_weight : (0 : Nat) * 16 = 0 := rfl

end SubintervalTraceCodes
