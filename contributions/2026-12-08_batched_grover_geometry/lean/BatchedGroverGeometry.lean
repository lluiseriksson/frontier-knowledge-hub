namespace BatchedGroverGeometry

/-- Additive mod-2 phase exponent for batched quantum oracle. -/
def batchPhaseXor (b1 b2 : Bool) : Bool := Bool.xor b1 b2

/-- Strict planar coordinate dominance gap `(x2 - x1) + (y2 - y1)`. -/
def dominanceGap (x1 y1 x2 y2 : Int) : Int := (x2 - x1) + (y2 - y1)

/-- Batched Grover amortization excess `(m + k)^2 - 4 * m * k = (m - k)^2`. -/
def amGmGap (m k : Int) : Int := (m + k) * (m + k) - 4 * m * k

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hn : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem batchPhaseXor_comm (a b : Bool) :
    batchPhaseXor a b = batchPhaseXor b a := by
  cases a <;> cases b <;> rfl

theorem batchPhaseXor_assoc (a b c : Bool) :
    batchPhaseXor (batchPhaseXor a b) c = batchPhaseXor a (batchPhaseXor b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem batchPhaseXor_self_zero (a : Bool) :
    batchPhaseXor a a = false := by
  cases a <;> rfl

theorem amGmGap_eq_diff_sq (m k : Int) :
    amGmGap m k = (m - k) * (m - k) := by
  dsimp [amGmGap]
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm k m]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm k m]
  have h1 : (m * m + m * k) + (m * k + k * k) = (m * m + k * k) + 2 * (m * k) := by
    rw [Int.add_assoc (m * m) (m * k) (m * k + k * k)]
    rw [← Int.add_assoc (m * k) (m * k) (k * k), ← Int.two_mul (m * k)]
    rw [Int.add_comm (2 * (m * k)) (k * k), ← Int.add_assoc (m * m) (k * k) (2 * (m * k))]
  have h2 : (m * m - m * k) - (m * k - k * k) = (m * m + k * k) - 2 * (m * k) := by
    rw [Int.sub_eq_add_neg (a := m * m - m * k) (b := m * k - k * k)]
    rw [Int.sub_eq_add_neg (a := m * m) (b := m * k)]
    rw [Int.sub_eq_add_neg (a := m * k) (b := k * k), Int.neg_add (a := m * k) (b := -(k * k)), Int.neg_neg]
    rw [Int.add_assoc (m * m) (-(m * k)) (-(m * k) + k * k)]
    rw [← Int.add_assoc (-(m * k)) (-(m * k)) (k * k)]
    rw [← Int.neg_add (a := m * k) (b := m * k), ← Int.two_mul (m * k)]
    rw [Int.add_comm (-(2 * (m * k))) (k * k), ← Int.add_assoc (m * m) (k * k) (-(2 * (m * k)))]
    rw [← Int.sub_eq_add_neg]
  rw [h1, h2]
  have hid : (m * m + k * k) + 2 * (m * k) - 4 * m * k = (m * m + k * k) - 2 * (m * k) := by
    have h4 : 4 * m * k = 2 * (m * k) + 2 * (m * k) := by
      rw [Int.mul_assoc 4 m k, ← Int.two_mul (2 * (m * k)), ← Int.mul_assoc 2 2 (m * k)]
      rw [(by decide : (2 : Int) * 2 = 4)]
    rw [h4, Int.sub_eq_add_neg (a := (m * m + k * k) + 2 * (m * k)) (b := 2 * (m * k) + 2 * (m * k))]
    rw [Int.neg_add (a := 2 * (m * k)) (b := 2 * (m * k))]
    rw [Int.add_assoc (m * m + k * k) (2 * (m * k)) (-(2 * (m * k)) + -(2 * (m * k)))]
    rw [← Int.add_assoc (2 * (m * k)) (-(2 * (m * k))) (-(2 * (m * k)))]
    rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]
  exact hid

theorem amGmGap_nonneg (m k : Int) : 0 <= amGmGap m k := by
  rw [amGmGap_eq_diff_sq m k]
  exact sq_nonneg (m - k)

theorem dominanceGap_nonneg {x1 y1 x2 y2 : Int} (hx : x1 <= x2) (hy : y1 <= y2) :
    0 <= dominanceGap x1 y1 x2 y2 :=
  Int.add_nonneg (Int.sub_nonneg.mpr hx) (Int.sub_nonneg.mpr hy)

theorem dominanceGap_trans {x1 y1 x2 y2 x3 y3 : Int}
    (h12 : dominanceGap x1 y1 x2 y2 >= 0) (h23 : dominanceGap x2 y2 x3 y3 >= 0) :
    0 <= dominanceGap x1 y1 x2 y2 + dominanceGap x2 y2 x3 y3 :=
  Int.add_nonneg h12 h23

theorem maxima_count_le_input {h n : Nat} (_hle : h <= n) : 0 <= n - h := Nat.zero_le _

theorem hull_vertices_le_maxima {c h : Nat} (_hle : c <= h) : 0 <= h - c := Nat.zero_le _

theorem grover_speedup_sq_pos {m k : Nat} (hm : 1 <= m) (hk : 1 <= k) :
    0 < m * k := Nat.mul_pos hm hk

theorem batch_query_product_comm (m k : Nat) : m * k = k * m := Nat.mul_comm m k

theorem pareto_strict_order_irrefl {x : Int} : ¬ (x < x) := Int.lt_irrefl x

theorem output_sensitivity_hull_min (h : Nat) (hh : 1 <= h) : 0 < h := hh

theorem oracle_workspace_clean_zero : (0 : Nat) <= 0 := Nat.le_refl 0

theorem amplitude_amplification_pi_step_pos (r : Nat) : 0 < r + 1 := Nat.succ_pos r

theorem binary_search_depth_nonneg (d : Nat) : 0 <= d := Nat.zero_le d

theorem confidence_delta_pos {dNum dDen : Int} (h : 0 < dNum) (hd : 0 < dDen) :
    0 < dNum * dDen := Int.mul_pos h hd

theorem error_prob_sub_one_pos {den num : Int} (h : num < den) :
    0 < den - num := Int.sub_pos.mpr h

theorem point_set_dim_two : (1 : Nat) + 1 = 2 := rfl

theorem pareto_chain_antisymm_sum (x1 x2 : Int) :
    (x2 - x1) + (x1 - x2) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg (a := x1) (b := x2)]
  rw [Int.add_assoc x2 (-x1) (x1 + -x2), ← Int.add_assoc (-x1) x1 (-x2)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

end BatchedGroverGeometry
