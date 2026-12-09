/-
  arXiv:2612.10438 — TCSC: Time-Consistent Synchronization and Completion
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TimeConsistentSync

def sensorLag (tNow tStamp : Int) : Int := tNow - tStamp
def syncSkewDiff (t1 t2 : Int) : Int := t2 - t1
def modalCountSum (m1 m2 : Int) : Int := m1 + m2

theorem lag_nonneg_causal {tNow tStamp : Int} (h : tStamp <= tNow) :
    0 <= sensorLag tNow tStamp := Int.sub_nonneg.mpr h

theorem ideal_sync_lag_zero (tNow : Int) : sensorLag tNow tNow = 0 := Int.sub_self tNow

theorem lag_skew_eq_stamp_diff (tNow t1 t2 : Int) :
    sensorLag tNow t1 - sensorLag tNow t2 = syncSkewDiff t1 t2 := by
  unfold sensorLag syncSkewDiff
  have s1 : tNow - t1 = tNow + -t1 := Int.sub_eq_add_neg
  have s2 : tNow - t2 = tNow + -t2 := Int.sub_eq_add_neg
  have s3 : (tNow + -t1) - (tNow + -t2) = (tNow + -t1) + -(tNow + -t2) := Int.sub_eq_add_neg
  have s4 : t2 - t1 = t2 + -t1 := Int.sub_eq_add_neg
  rw [s1, s2, s3, s4, Int.neg_add, Int.neg_neg t2]
  rw [Int.add_assoc tNow (-t1) (-tNow + t2), Int.add_comm (-t1) (-tNow + t2)]
  rw [Int.add_assoc (-tNow) t2 (-t1), ← Int.add_assoc tNow (-tNow) (t2 + -t1), Int.add_right_neg, Int.zero_add]

theorem sync_skew_antisymm (t1 t2 : Int) :
    syncSkewDiff t1 t2 + syncSkewDiff t2 t1 = 0 := by
  unfold syncSkewDiff
  have s1 : t2 - t1 = t2 + -t1 := Int.sub_eq_add_neg
  have s2 : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [s1, s2, Int.add_assoc t2 (-t1) (t1 + -t2), ← Int.add_assoc (-t1) t1 (-t2)]
  rw [Int.add_left_neg, Int.zero_add]
  exact Int.add_right_neg t2

theorem modal_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem lag_monotone_clock {tA tB tStamp : Int} (h : tA <= tB) :
    sensorLag tA tStamp <= sensorLag tB tStamp := by
  unfold sensorLag
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-tStamp)

theorem modal_sum_comm (m1 m2 : Int) : modalCountSum m1 m2 = modalCountSum m2 m1 :=
  Int.add_comm m1 m2

theorem clock_offset_invar (a b c : Int) : (a + c) - (b + c) = a - b := by
  have ha : (a + c) - (b + c) = (a + c) + -(b + c) := Int.sub_eq_add_neg
  have hb : a - b = a + -b := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a c (-b + -c)]
  rw [Int.add_comm (-b) (-c), ← Int.add_assoc c (-c) (-b), Int.add_right_neg, Int.zero_add]

theorem sync_error_sq_even (e : Int) : (-e) * (-e) = e * e := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem buffer_partition_split (obs miss tot : Int) (h : obs + miss = tot) (hm : 0 <= miss) :
    obs <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hm

theorem history_weight_scale {w1 w2 f : Int} (hw : w1 <= w2) (hf : 0 <= f) :
    w1 * f <= w2 * f := Int.mul_le_mul_of_nonneg_right hw hf

theorem zero_jitter_mul (d : Int) : 0 * d = 0 := Int.zero_mul d

theorem sample_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem arrival_gap_pos {t1 t2 : Int} (h : t1 < t2) : 0 < t2 - t1 := Int.sub_pos.mpr h

theorem timestamp_cancel (t : Int) : t + -t = 0 := Int.add_right_neg t

theorem packet_rate_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem horizon_sq_pos {h : Int} (hh : 1 <= h) : 0 < h * h := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh
  exact Int.mul_pos hp hp

theorem sim_real_sum_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= a + b :=
  Int.add_nonneg ha hb

theorem latency_strict_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b :=
  Int.add_pos ha hb

theorem temporal_sync_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end TimeConsistentSync
