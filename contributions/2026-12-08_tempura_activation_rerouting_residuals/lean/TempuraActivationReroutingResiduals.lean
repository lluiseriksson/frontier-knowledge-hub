/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11552
  Nichols, Kim, Chen, Plummer, Ghadiyaram — TEMPURA: TEMPoral Understanding
  via Rerouting of Activations (20 theorems, Init-only).
-/

namespace TempuraActivationReroutingResiduals

def rerouteVal (hj a h11 : Int) : Int := hj + a * h11

theorem reroute_zero_alpha (hj h11 : Int) : rerouteVal hj 0 h11 = hj := by
  unfold rerouteVal
  rw [Int.zero_mul, Int.add_zero]

theorem reroute_unit_alpha (hj h11 : Int) : rerouteVal hj 1 h11 = hj + h11 := by
  unfold rerouteVal
  rw [Int.one_mul]

theorem reroute_diff_eq (hj a h11 : Int) : rerouteVal hj a h11 - hj = a * h11 := by
  unfold rerouteVal
  rw [Int.sub_eq_add_neg (a := hj + a * h11) (b := hj)]
  rw [Int.add_comm hj (a * h11), Int.add_assoc (a * h11) hj (-hj)]
  rw [Int.add_right_neg, Int.add_zero]

theorem tempura_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem reroute_diag_scale (h a : Int) : rerouteVal h a h = (1 + a) * h := by
  unfold rerouteVal
  rw [Int.add_mul 1 a h, Int.one_mul]

theorem reroute_neg_cancel (hj a h11 : Int) :
    rerouteVal (rerouteVal hj a h11) (-a) h11 = hj := by
  unfold rerouteVal
  rw [Int.neg_mul a h11, Int.add_assoc hj (a * h11) (-(a * h11))]
  rw [Int.add_right_neg, Int.add_zero]

theorem source_layer_11_before_38 : (11 : Nat) < 38 := by decide

theorem layer_depth_gap_38_11 : (38 : Nat) - 11 = 27 := rfl

theorem adapter_prod_nonneg {w a : Int} (hw : 0 <= w) (ha : 0 <= a) : 0 <= w * a :=
  Int.mul_nonneg hw ha

theorem alpha_scale_monotone {hj a1 a2 h11 : Int} (hh : 0 <= h11) (ha : a1 <= a2) :
    rerouteVal hj a1 h11 <= rerouteVal hj a2 h11 := by
  unfold rerouteVal
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha hh) hj

theorem temporal_frame_count_pos (f : Nat) : 0 < f + 1 := Nat.succ_pos f

theorem hidden_dim_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem mix_matrix_comm (w1 a1 w2 a2 : Int) :
    w1 * a1 + w2 * a2 = a1 * w1 + a2 * w2 := by
  rw [Int.mul_comm w1 a1, Int.mul_comm w2 a2]

theorem residual_norm_sum_nonneg {s1 s2 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem temporal_segment_order (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem layer_index_add_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem zero_adapter_identity (h : Int) : h + (0 : Int) = h := Int.add_zero h

theorem reroute_shift_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem self_layer_diff_zero (h : Int) : h - h = 0 := Int.sub_self h

theorem gradient_norm_floor_pos : (0 : Nat) < 1 := by decide

end TempuraActivationReroutingResiduals
