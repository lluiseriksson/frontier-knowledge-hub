namespace QuantumScatteringFixedPointError

/-- Effective active shift bits `q = min(nx, l - 1)` in truncated multiplication. -/
def truncCount (nx l : Nat) : Nat := Nat.min nx (l - 1)

/-- Truncated multiplication error envelope numerator `q + 1`. -/
def truncErrUlps (nx l : Nat) : Nat := truncCount nx l + 1

/-- Phase-gradient bitwidth threshold `2 ^ b` in `Nat`. -/
def pow2 (n : Nat) : Nat := 2 ^ n

theorem truncCount_le_nx (nx l : Nat) : truncCount nx l <= nx := by
  dsimp [truncCount]
  exact Nat.min_le_left nx (l - 1)

theorem truncCount_le_pred_l (nx l : Nat) : truncCount nx l <= l - 1 := by
  dsimp [truncCount]
  exact Nat.min_le_right nx (l - 1)

theorem truncErrUlps_pos (nx l : Nat) : 1 <= truncErrUlps nx l := by
  dsimp [truncErrUlps]
  exact Nat.succ_le_succ (Nat.zero_le _)

theorem truncErrUlps_le_nx_succ (nx l : Nat) : truncErrUlps nx l <= nx + 1 := by
  dsimp [truncErrUlps]
  exact Nat.succ_le_succ (truncCount_le_nx nx l)

theorem truncErrUlps_le_l {nx l : Nat} (hl : 1 <= l) : truncErrUlps nx l <= l := by
  dsimp [truncErrUlps]
  have h1 : truncCount nx l + 1 <= (l - 1) + 1 := Nat.succ_le_succ (truncCount_le_pred_l nx l)
  rw [Nat.sub_add_cancel hl] at h1
  exact h1

theorem division_remainder_lt_denom (num B : Nat) (hB : 0 < B) : num % B < B :=
  Nat.mod_lt num hB

theorem division_identity (A n B : Nat) (hB : 0 < B) :
    B * ((2 ^ n * A) / B) + (2 ^ n * A) % B = 2 ^ n * A := by
  have _ := hB
  exact Nat.div_add_mod (2 ^ n * A) B

theorem division_one_sided_nonneg (A n B : Nat) (hB : 0 < B) :
    B * ((2 ^ n * A) / B) <= 2 ^ n * A := by
  have h := division_identity A n B hB
  have hle : B * ((2 ^ n * A) / B) <= B * ((2 ^ n * A) / B) + (2 ^ n * A) % B :=
    Nat.le_add_right _ _
  rw [h] at hle
  exact hle

theorem division_upper_ulp_bound (A n B : Nat) (hB : 0 < B) :
    2 ^ n * A < B * ((2 ^ n * A) / B + 1) := by
  rw [Nat.mul_add B _ 1, Nat.mul_one B]
  have hid := division_identity A n B hB
  have hmod : (2 ^ n * A) % B < B := Nat.mod_lt (2 ^ n * A) hB
  have hlt := Nat.add_lt_add_left hmod (B * ((2 ^ n * A) / B))
  rw [hid] at hlt
  exact hlt

theorem pow2_pos (n : Nat) : 0 < pow2 n := by
  dsimp [pow2]
  exact Nat.pow_pos (by decide)

theorem pow2_double (n : Nat) : pow2 (n + 1) = 2 * pow2 n := by
  dsimp [pow2]
  rw [Nat.pow_succ, Nat.mul_comm]

theorem pow2_add (a b : Nat) : pow2 (a + b) = pow2 a * pow2 b := by
  dsimp [pow2]
  exact Nat.pow_add 2 a b

theorem pow2_mono {a b : Nat} (h : a <= b) : pow2 a <= pow2 b := by
  dsimp [pow2]
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    rw [Nat.pow_succ]
    have h2 : 1 <= 2 := by decide
    have hm : 2 ^ a * 1 <= 2 ^ _ * 2 := Nat.mul_le_mul ih h2
    rw [Nat.mul_one] at hm
    exact hm

theorem strang_twelfth_scaling (t dt alpha2 : Int) : 12 * (t * (dt * dt) * alpha2) = (12 * t) * (dt * dt * alpha2) := by
  rw [Int.mul_assoc t (dt * dt) alpha2, Int.mul_assoc 12 t (dt * dt * alpha2)]

theorem strang_second_order_positive {t dt alpha2 : Int} (ht : 0 < t) (hdt : 0 < dt) (ha : 0 <= alpha2) :
    0 <= t * (dt * dt) * alpha2 :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le_of_lt ht) (Int.mul_nonneg (Int.le_of_lt hdt) (Int.le_of_lt hdt))) ha

theorem kinetic_phase_sub_budget (epsT : Int) (h : 0 < epsT) : 0 < 18 * epsT :=
  Int.mul_pos (by decide) h

theorem max_bitwidth_at_least_one (b : Nat) : 1 <= Nat.max 1 b :=
  Nat.le_max_left 1 b

theorem fixed_point_order_nx_ny {nx l ny : Nat} (h1 : nx <= l) (h2 : l <= ny) : nx <= ny :=
  Nat.le_trans h1 h2

theorem register_shift_nonneg {nx ny l : Nat} (h1 : l <= ny) : l <= nx + ny :=
  Nat.le_trans h1 (Nat.le_add_left ny nx)

theorem end_to_end_total_error_pos {e1 e2 e3 : Int} (h1 : 0 <= e1) (h2 : 0 <= e2) (h3 : 0 < e3) :
    0 < e1 + e2 + e3 :=
  Int.add_pos_of_nonneg_of_pos (Int.add_nonneg h1 h2) h3

end QuantumScatteringFixedPointError
