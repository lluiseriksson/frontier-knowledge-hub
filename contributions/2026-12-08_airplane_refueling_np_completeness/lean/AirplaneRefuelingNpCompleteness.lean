namespace AirplaneRefuelingNpCompleteness

/-- Completion time `z_j = s_j + c_j`. -/
def compTime (s c : Int) : Int := s + c

/-- Quadratic Partition defect contribution `c^2 * (s - t)^2`. -/
def partDefect (c s t : Int) : Int := (c * c) * ((s - t) * (s - t))

/-- Remaining aircraft fuel consumption rate `gamma`. -/
def dropoutRate (rem c : Int) : Int := rem - c

theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem compTime_gt_start {s c : Int} (hc : 0 < c) : s < compTime s c := by
  dsimp [compTime]
  have h := Int.add_lt_add_left hc s
  rw [Int.add_zero] at h
  exact h

theorem telescope_sq_step (s c : Int) :
    compTime s c * compTime s c - s * s - c * c = 2 * c * s := by
  dsimp [compTime]
  rw [Int.add_mul s c (s + c), Int.mul_add s s c, Int.mul_add c s c, Int.mul_comm c s]
  -- (s*s + s*c) + (s*c + c*c) = (s*s + c*c) + 2*(s*c)
  rw [← Int.add_assoc (s * s + s * c) (s * c) (c * c)]
  rw [Int.add_assoc (s * s) (s * c) (s * c), ← Int.two_mul (s * c)]
  rw [Int.add_assoc (s * s) (2 * (s * c)) (c * c), Int.add_comm (2 * (s * c)) (c * c)]
  rw [← Int.add_assoc (s * s) (c * c) (2 * (s * c))]
  rw [Int.sub_eq_add_neg (a := s * s + c * c + 2 * (s * c)) (b := s * s)]
  rw [Int.add_assoc (s * s) (c * c) (2 * (s * c)), Int.add_comm (c * c) (2 * (s * c))]
  rw [Int.add_assoc (s * s) (2 * (s * c) + c * c) (-(s * s))]
  rw [Int.add_comm (2 * (s * c) + c * c) (-(s * s)), ← Int.add_assoc (s * s) (-(s * s)) (2 * (s * c) + c * c)]
  rw [Int.add_right_neg, Int.zero_add, Int.add_sub_cancel]
  rw [Int.mul_comm s c]
  exact (Int.mul_assoc 2 c s).symm

theorem moment_swap_pair (c1 c2 : Int) :
    c1 * 0 + c2 * c1 = c2 * 0 + c1 * c2 := by
  rw [Int.mul_zero, Int.mul_zero, Int.zero_add, Int.zero_add, Int.mul_comm]

theorem cubic_single_step_factor (c s : Int) :
    3 * c * s * compTime s c = 3 * (c * (s * (s + c))) := by
  dsimp [compTime]
  rw [Int.mul_assoc 3 c s, Int.mul_assoc 3 (c * s) (s + c), Int.mul_assoc c s (s + c)]

theorem quartic_remainder_nonneg (c s : Int) : 0 <= 2 * ((c * c) * (s * s)) :=
  Int.mul_nonneg (by decide) (Int.mul_nonneg (sq_nonneg_int c) (sq_nonneg_int s))

theorem quartic_identity_linear_check (s c : Int) :
    compTime s c ^ 2 - s ^ 2 - c ^ 2 = 2 * c * s := by
  have hp : forall x : Int, x ^ 2 = x * x := by
    intro x
    rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]
  rw [hp (compTime s c), hp s, hp c]
  exact telescope_sq_step s c

theorem partDefect_nonneg (c s t : Int) : 0 <= partDefect c s t := by
  dsimp [partDefect]
  exact Int.mul_nonneg (sq_nonneg_int c) (sq_nonneg_int (s - t))

theorem partDefect_zero_at_target (c t : Int) : partDefect c t t = 0 := by
  dsimp [partDefect]
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem balanced_gap_strict {r K L : Int} (h : K + L <= r) (hL : 0 < L) : K < r := by
  have hk : K < K + L := by
    have ha := Int.add_lt_add_left hL K
    rw [Int.add_zero] at ha
    exact ha
  exact Int.lt_of_lt_of_le hk h

theorem balanced_gap_width {rB rU K L : Int} (hb : rB <= K) (hu : K + L <= rU) :
    L <= rU - rB := by
  have h1 : rB + L <= K + L := Int.add_le_add_right hb L
  have h2 : rB + L <= rU := Int.le_trans h1 hu
  have h3 := Int.add_le_add_right h2 (-rB)
  rw [Int.add_comm rB L, Int.add_assoc L rB (-rB), Int.add_right_neg, Int.add_zero] at h3
  rw [← Int.sub_eq_add_neg (a := rU) (b := rB)] at h3
  exact h3

theorem dropout_rate_monotone {rem c : Int} (hc : 0 < c) : dropoutRate rem c < rem := by
  dsimp [dropoutRate]
  have h := Int.add_lt_add_left hc (rem - c)
  rw [Int.sub_add_cancel, Int.add_zero] at h
  exact h

theorem reverse_order_index_involutive (n i : Nat) (h : i <= n) : n - (n - i) = i := by
  have hadd : (n - i) + i = n := Nat.sub_add_cancel h
  rw [← hadd, Nat.add_sub_cancel (n - i) i, Nat.add_comm (n - i) i, Nat.add_sub_cancel i (n - i)]

theorem range_stage_positive {v g : Int} (hv : 0 < v) (hg : 0 < g) : 0 < v * g :=
  Int.mul_pos hv hg

theorem auxiliary_dummy_first_margin {w z : Int} (h : w < z) : 0 < z - w :=
  Int.sub_pos.mpr h

theorem tank_weight_pos_sum {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b :=
  Int.add_pos ha hb

theorem fuel_prefix_additive (s c1 c2 : Int) : (s + c1) + c2 = s + (c1 + c2) :=
  Int.add_assoc s c1 c2

theorem inverse_rate_order {g1 g2 v : Int} (hv : 0 < v) (hg : g1 <= g2) : v * g1 <= v * g2 :=
  Int.mul_le_mul_of_nonneg_left hg (Int.le_of_lt hv)

theorem schedule_total_weight_conserved (a b c : Int) : (a + b) + c = c + (a + b) :=
  Int.add_comm (a + b) c

theorem shifted_threshold_positive {K L : Int} (hK : 0 <= K) (hL : 0 < L) : 0 < K + L :=
  Int.add_pos_of_nonneg_of_pos hK hL

end AirplaneRefuelingNpCompleteness
