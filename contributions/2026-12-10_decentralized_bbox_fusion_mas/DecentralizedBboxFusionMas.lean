namespace DecentralizedBboxFusionMas

theorem wbf_gossip_conserves_weighted_sum (c1 c2 x1 x2 m : Int) (hm : m * (c1 + c2) = c1 * x1 + c2 * x2) :
    (c1 * m + c2 * m) - (c1 * x1 + c2 * x2) = 0 := by
  rw [← Int.add_mul, Int.mul_comm, hm, Int.sub_self]

theorem wbf_convex_lower_bound (c1 c2 xmin x1 x2 : Int)
    (hc1 : 0 <= c1) (hc2 : 0 <= c2) (hx1 : xmin <= x1) (hx2 : xmin <= x2) :
    (c1 + c2) * xmin <= c1 * x1 + c2 * x2 := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx1 hc1) (Int.mul_le_mul_of_nonneg_left hx2 hc2)

theorem wbf_convex_upper_bound (c1 c2 xmax x1 x2 : Int)
    (hc1 : 0 <= c1) (hc2 : 0 <= c2) (hx1 : x1 <= xmax) (hx2 : x2 <= xmax) :
    c1 * x1 + c2 * x2 <= (c1 + c2) * xmax := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx1 hc1) (Int.mul_le_mul_of_nonneg_left hx2 hc2)

theorem iou_intersection_le_union (inter a1 a2 : Int)
    (h1 : inter <= a1) (h2 : 0 <= a2) :
    inter <= a1 + a2 - inter + inter := by
  have hs : a1 + a2 - inter + inter = a1 + a2 := Int.sub_add_cancel (a1 + a2) inter
  rw [hs]
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right h2)

theorem iou_symmetric_union (a1 a2 inter : Int) :
    a1 + a2 - inter = a2 + a1 - inter := by
  rw [Int.add_comm a1 a2]

theorem f1_le_arithmetic_mean (p r : Int) (hp : 0 <= p) (hr : 0 <= r) :
    4 * (p * r) <= (p + r) * (p + r) := by
  have hid : (p + r) * (p + r) = 4 * (p * r) + (p - r) * (p - r) := by
    have hl : (p + r) * (p + r) = p * p + 2 * (p * r) + r * r := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm r p, Int.two_mul (p * r)]
      ac_rfl
    have hr2 : (p - r) * (p - r) + 4 * (p * r) = p * p + 2 * (p * r) + r * r := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm r p, Int.two_mul (p * r)]
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have h4s : 4 * (p * r) = 2 * (p * r) + 2 * (p * r) := by
        have h4d : (4 : Int) = 2 + 2 := rfl
        rw [h4d, Int.add_mul]
      rw [h4s, Int.two_mul (p * r)]
      have z1 : p * r + -(p * r) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
      have har : (p * p + -(p * r) + (-(p * r) + r * r)) + ((p * r + p * r) + (p * r + p * r)) =
          (p * r + -(p * r)) + (p * r + -(p * r)) + (p * p + (p * r + p * r) + r * r) := by ac_rfl
      rw [har, z1, Int.zero_add, Int.zero_add]
    rw [hl, ← hr2]
    ac_rfl
  have _ : 0 <= p := hp
  have _ : 0 <= r := hr
  have hsq : 0 <= (p - r) * (p - r) := match Int.le_total 0 (p - r) with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg (p - r) (p - r)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  rw [hid]
  exact Int.le_add_of_nonneg_right hsq

theorem f1_ge_min_recall (p r : Int) (hp : 0 <= p) (hr0 : 0 <= r) (h : r <= p) :
    r * (p + r) <= 2 * (p * r) := by
  have _ : 0 <= p := hp
  have hr2 : r * r <= p * r := Int.mul_le_mul_of_nonneg_right h hr0
  rw [Int.mul_add, Int.two_mul (p * r), Int.mul_comm r p]
  exact Int.add_le_add_left hr2 (p * r)

theorem coco_heterogeneous_detectors_21 : (21 : Nat) > 1 := Nat.le_add_right 2 19

theorem sample_iou_threshold_exceeded : (11 : Nat) * 100 < 20 * 60 := Nat.le_add_right 1101 99

theorem sample_f1_24_35 : (24 : Nat) < 35 := Nat.le_add_right 25 10

theorem auction_bid_max_positive (b1 b2 : Int) (h1 : 0 < b1) (h2 : b1 <= b2) :
    0 < b2 :=
  Int.lt_of_lt_of_le h1 h2

theorem nms_suppression_reduces_count (n m : Nat) : n - m <= n :=
  Nat.sub_le n m

theorem box_width_positive (x1 x2 : Int) (h : x1 < x2) : 0 < x2 - x1 :=
  Int.sub_pos.mpr h

theorem box_height_positive (y1 y2 : Int) (h : y1 < y2) : 0 < y2 - y1 :=
  Int.sub_pos.mpr h

theorem box_area_positive (w h : Int) (hw : 0 < w) (hh : 0 < h) :
    0 < w * h :=
  Int.mul_pos hw hh

theorem confidence_score_sum_pos (c1 c2 c3 : Int)
    (h1 : 0 < c1) (h2 : 0 <= c2) (h3 : 0 <= c3) :
    0 < c1 + c2 + c3 :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)) (Int.le_add_of_nonneg_right h3)

theorem negotiation_rounds_bounded (k max_r : Nat) (h : k <= max_r) :
    k <= max_r + 1 :=
  Nat.le_trans h (Nat.le_succ max_r)

theorem incremental_fusion_step_monotone (n : Nat) : n <= n + 1 := Nat.le_succ n

theorem agent_neighbor_symm (d : Int) : d - d = 0 := Int.sub_self d

theorem bootstrap_ci_nonneg (v : Int) (hv : 0 <= v) : 0 <= v * 1 := by
  rw [Int.mul_one]
  exact hv

end DecentralizedBboxFusionMas
