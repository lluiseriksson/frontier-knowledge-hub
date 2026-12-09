/-
  arXiv:2612.10392 — Loop-Trace Estimators for Multipoint Correlations in QMC
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace QmcLoopTraceSpinRotation

def cyclicTrace2 (a00 a01 a10 a11 b00 b01 b10 b11 : Int) : Int :=
  (a00 * b00 + a01 * b10) + (a10 * b01 + a11 * b11)
def su2NormNum (c s nx ny nz : Int) : Int := c * c + s * s * (nx * nx + ny * ny + nz * nz)
def doubleAngleDiff (c s : Int) : Int := c * c - s * s

theorem matrix_trace_cyclic (a00 a01 a10 a11 b00 b01 b10 b11 : Int) :
    cyclicTrace2 a00 a01 a10 a11 b00 b01 b10 b11 =
      cyclicTrace2 b00 b01 b10 b11 a00 a01 a10 a11 := by
  unfold cyclicTrace2
  rw [Int.mul_comm a00 b00, Int.mul_comm a01 b10, Int.mul_comm a10 b01, Int.mul_comm a11 b11]
  rw [Int.add_assoc (b00 * a00) (b10 * a01) (b01 * a10 + b11 * a11)]
  rw [Int.add_comm (b10 * a01) (b01 * a10 + b11 * a11), Int.add_assoc (b01 * a10) (b11 * a11) (b10 * a01)]
  rw [← Int.add_assoc (b00 * a00) (b01 * a10) (b11 * a11 + b10 * a01), Int.add_comm (b11 * a11) (b10 * a01)]

theorem su2_norm_nonneg (c s nx ny nz : Int) : 0 <= su2NormNum c s nx ny nz := by
  unfold su2NormNum
  have sq (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sq c) (Int.mul_nonneg (sq s) (Int.add_nonneg (Int.add_nonneg (sq nx) (sq ny)) (sq nz)))

theorem su2_pi_flip_trace : doubleAngleDiff 0 1 = -1 := by
  unfold doubleAngleDiff
  decide

theorem double_angle_le_unit {c s : Int} : doubleAngleDiff c s <= c * c := by
  unfold doubleAngleDiff
  have sq : 0 <= s * s := by
    rcases Int.le_total 0 s with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -s := Int.neg_nonneg_of_nonpos h
      have hs : s * s = (-s) * (-s) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  rw [Int.sub_eq_add_neg]
  have hneg := Int.neg_nonpos_of_nonneg sq
  have ha := Int.add_le_add_left hneg (c * c)
  rw [Int.add_zero] at ha
  exact ha

theorem loop_vertex_count_pos {m : Int} (hm : 1 <= m) : 0 < m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem spin_half_id_trace : (1 : Int) + 1 = 2 := by decide

theorem worldline_time_shift (t1 t2 d : Int) : (t1 + d) - (t2 + d) = t1 - t2 := by
  have ha : (t1 + d) - (t2 + d) = (t1 + d) + -(t2 + d) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 d (-t2 + -d)]
  rw [Int.add_comm (-t2) (-d), ← Int.add_assoc d (-d) (-t2), Int.add_right_neg, Int.zero_add]

theorem spin_flip_even (s : Int) : (-s) * (-s) = s * s := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem cluster_bond_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem estimator_weight_scale {w1 w2 q : Int} (hw : w1 <= w2) (hq : 0 <= q) :
    w1 * q <= w2 * q := Int.mul_le_mul_of_nonneg_right hw hq

theorem zero_angle_sine_zero (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem multipoint_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem pauli_cancel_zero (p : Int) : p + -p = 0 := Int.add_right_neg p

theorem beta_temp_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem loop_count_sq_pos {l : Int} (hl : 1 <= l) : 0 < l * l := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hl
  exact Int.mul_pos hp hp

theorem partition_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem imag_time_gap {t1 t2 : Int} (h : t1 <= t2) : 0 <= t2 - t1 := Int.sub_nonneg.mpr h

theorem correlator_sum_pos {c1 c2 : Int} (h1 : 0 < c1) (h2 : 0 < c2) : 0 < c1 + c2 :=
  Int.add_pos h1 h2

theorem unit_spin_norm : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem qmc_trace_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) : c1 <= cap :=
  Int.le_trans h1 h2

end QmcLoopTraceSpinRotation
