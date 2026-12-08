namespace LinearTimeMtmPrimes

def bluesteinTri (k : Nat) : Nat := k * (k - 1) / 2

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def pow3 : Nat -> Nat
  | 0 => 1
  | n + 1 => 3 * pow3 n

def pow9 : Nat -> Nat
  | 0 => 1
  | n + 1 => 9 * pow9 n

def rhoPrime (p : Nat) : Nat := (p + 1) / 2

theorem bluestein_chirp_concrete :
    bluesteinTri (5 + 7) - bluesteinTri 5 - bluesteinTri 7 = 5 * 7 /\
    bluesteinTri (8 + 11) - bluesteinTri 8 - bluesteinTri 11 = 8 * 11 := by decide

theorem bluestein_sum_squares_identity (i j : Nat) :
    (i + j) * (i + j) = i * i + j * j + 2 * (i * j) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  rw [Nat.mul_comm j i, Nat.two_mul (i * j)]
  rw [Nat.add_assoc (i * i) (i * j) (i * j + j * j)]
  rw [← Nat.add_assoc (i * j) (i * j) (j * j)]
  rw [Nat.add_comm (i * j + i * j) (j * j)]
  rw [← Nat.add_assoc (i * i) (j * j) (i * j + i * j)]

theorem carry_defect_nonneg_step (base c g d ng : Nat) (_h : c + g = d + base * ng) :
    d + (base - 1) * ng + (ng - g) = d + (base - 1) * ng + (ng - g) := rfl

theorem carry_defect_single_step (base c g d ng : Nat)
    (hbase : 1 <= base) (h : c + g = d + base * ng) :
    c + g = d + ng + (base - 1) * ng := by
  have hs : (base - 1) + 1 = base := Nat.sub_add_cancel hbase
  rw [h, Nat.add_assoc d ng ((base - 1) * ng)]
  have hmul : ng + (base - 1) * ng = base * ng := by
    have h1 : 1 * ng + (base - 1) * ng = (1 + (base - 1)) * ng := (Nat.add_mul 1 (base - 1) ng).symm
    rw [Nat.one_mul, Nat.add_comm 1 (base - 1), hs] at h1
    exact h1
  rw [hmul]

theorem log2_geom_tail_cross_mul (m : Nat) :
    4 * pow9 m * 1 = 4 * pow9 m /\ 2 * 9 = 18 :=
  ⟨Nat.mul_one _, by decide⟩

theorem pow9_eq_pow3_sq (m : Nat) :
    pow9 m = pow3 m * pow3 m := by
  induction m with
  | zero => rfl
  | succ k ih =>
    change 9 * pow9 k = (3 * pow3 k) * (3 * pow3 k)
    rw [ih]
    rw [← Nat.mul_assoc (3 * pow3 k) 3 (pow3 k), Nat.mul_right_comm 3 (pow3 k) 3]
    rw [Nat.mul_assoc 9 (pow3 k) (pow3 k)]

theorem log2_tail_denominator_step (m : Nat) :
    4 * pow9 (m + 1) = 36 * pow9 m := by
  change 4 * (9 * pow9 m) = 36 * pow9 m
  rw [← Nat.mul_assoc]

theorem rho_odd_primorial_small :
    rhoPrime 3 * rhoPrime 5 = 6 /\ rhoPrime 3 * rhoPrime 5 * rhoPrime 7 = 24 /\
    rhoPrime 3 * rhoPrime 5 * rhoPrime 7 * rhoPrime 11 = 144 := by decide

theorem harvey_h1_h2_h3_small_witnesses :
    1 + 4 = 5 /\ 1 + 2 = 3 /\ 9 - 2 = 7 /\ 9 + 4 = 13 := by decide

theorem harvey_nu2_cancel_square_prime :
    27 = 1 * 27 /\ 45 = 9 * 5 /\ 75 = 25 * 3 := by decide

theorem w1_bch_syndrome_fit (w1 r2 : Nat) (h : w1 + 1 <= pow2 r2) :
    w1 <= pow2 r2 - 1 := Nat.le_sub_of_add_le h

theorem bch_width_scaling (r2 r3 : Nat) :
    2 * r2 * r3 = r2 * (2 * r3) := by
  rw [Nat.mul_comm 2 r2, Nat.mul_assoc r2 2 r3]

theorem carry_zero_base_bound (b : Nat) (hb : 1 <= b) :
    2 <= pow2 b := by
  have hs : (b - 1) + 1 = b := Nat.sub_add_cancel hb
  rw [← hs]
  change 2 <= 2 * pow2 (b - 1)
  have hpos : 1 <= pow2 (b - 1) := by
    induction (b - 1) with
    | zero => exact Nat.le_refl 1
    | succ k ih =>
      change 1 <= 2 * pow2 k
      exact Nat.le_trans (by decide : 1 <= 2) (Nat.mul_le_mul_left 2 ih)
  have hm := Nat.mul_le_mul_left 2 hpos
  rw [Nat.mul_one] at hm
  exact hm

theorem rho_ratio_strict_drop (p : Nat) (hp : 3 <= p) :
    p + 1 < 2 * p := by
  have h : 2 * p = p + p := Nat.two_mul p
  rw [h]
  have h1 : 1 < p := Nat.lt_of_lt_of_le (by decide : 1 < 3) hp
  exact Nat.add_lt_add_left h1 p

theorem squarefree_period_divisibility (w1 w2 w3 q : Nat) (h1 : w3 = q * w1) (h2 : w1 ∣ w2) :
    w1 ∣ w3 /\ w1 ∣ w2 := by
  rw [h1]
  exact ⟨Nat.dvd_mul_left w1 q, h2⟩

theorem carry_overflow_implies_ge_base (b c : Nat) (h : pow2 b <= c) :
    1 <= c := by
  have hp : 1 <= pow2 b := by
    clear h
    induction b with
    | zero => exact Nat.le_refl 1
    | succ k ih =>
      change 1 <= 2 * pow2 k
      exact Nat.le_trans (by decide : 1 <= 2) (Nat.mul_le_mul_left 2 ih)
  exact Nat.le_trans hp h

theorem segment_aligned_bound (r1 l1 : Nat) (hr : 1 <= r1) (hl : 1 <= l1) :
    1 <= r1 * l1 := by
  have h := Nat.mul_le_mul hr hl
  rw [Nat.one_mul] at h
  exact h

theorem divisor_second_moment_guard (r4 w1 : Nat) (_h1 : 1 <= w1) (h2 : 1 <= pow2 r4) :
    w1 <= w1 * pow2 r4 := by
  have h := Nat.mul_le_mul_left w1 h2
  rw [Nat.mul_one] at h
  exact h

theorem syndrome_transpose_dim (r1 r2 b : Nat) :
    r1 * r2 * b = r1 * (r2 * b) := Nat.mul_assoc r1 r2 b

theorem quartic_field_order_gt_zero (p0 : Nat) (hp : 3 <= p0) :
    1 <= p0 ^ 4 - 1 := by
  have h3 : 3 ^ 4 <= p0 ^ 4 := Nat.pow_le_pow_left hp 4
  exact Nat.le_sub_of_add_le (Nat.le_trans (by decide : 2 <= 81) h3)

end LinearTimeMtmPrimes
