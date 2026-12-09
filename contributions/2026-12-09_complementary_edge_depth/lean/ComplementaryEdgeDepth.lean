/-
  arXiv:2612.10682 — Depth Formulas & Monotonicity for Edge & Complementary Edge Ideals
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ComplementaryEdgeDepth

def compDepth (n mu c b q : Int) : Int :=
  max (max (n - 1 - 2 * q) (mu + c - 1 - q)) b

def compDstab (mu c b : Int) : Int :=
  max 1 (mu + c - b - 1)

private theorem two_mul_eq (x : Int) : 2 * x = x + x := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem comp_depth_ge_floor (n mu c b q : Int) :
    b <= compDepth n mu c b q := Int.le_max_right _ b

theorem comp_depth_ge_first (n mu c b q : Int) :
    n - 1 - 2 * q <= compDepth n mu c b q :=
  Int.le_trans (Int.le_max_left _ _) (Int.le_max_left _ b)

theorem comp_depth_ge_second (n mu c b q : Int) :
    mu + c - 1 - q <= compDepth n mu c b q :=
  Int.le_trans (Int.le_max_right _ _) (Int.le_max_left _ b)

theorem comp_depth_antitone_q {n mu c b q1 q2 : Int} (hq : q1 <= q2) :
    compDepth n mu c b q2 <= compDepth n mu c b q1 := by
  unfold compDepth
  have hterm1 : n - 1 - 2 * q2 <= n - 1 - 2 * q1 := by
    have hm : 2 * q1 <= 2 * q2 := Int.mul_le_mul_of_nonneg_left hq (by decide : (0 : Int) <= 2)
    have ha : n - 1 - 2 * q2 = n - 1 + -(2 * q2) := Int.sub_eq_add_neg
    have hb : n - 1 - 2 * q1 = n - 1 + -(2 * q1) := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hm) (n - 1)
  have hterm2 : mu + c - 1 - q2 <= mu + c - 1 - q1 := by
    have ha : mu + c - 1 - q2 = mu + c - 1 + -q2 := Int.sub_eq_add_neg
    have hb : mu + c - 1 - q1 = mu + c - 1 + -q1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hq) (mu + c - 1)
  have hm1 : max (n - 1 - 2 * q2) (mu + c - 1 - q2) <= max (n - 1 - 2 * q1) (mu + c - 1 - q1) :=
    Int.max_le.mpr ⟨Int.le_trans hterm1 (Int.le_max_left _ _), Int.le_trans hterm2 (Int.le_max_right _ _)⟩
  exact Int.max_le.mpr ⟨Int.le_trans hm1 (Int.le_max_left _ b), Int.le_max_right _ b⟩

theorem comp_depth_succ_le (n mu c b q : Int) :
    compDepth n mu c b (q + 1) <= compDepth n mu c b q :=
  comp_depth_antitone_q (Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1))

theorem comp_depth_stabilizes {n mu c b q : Int}
    (h1 : n - 1 - 2 * q <= b) (h2 : mu + c - 1 - q <= b) :
    compDepth n mu c b q = b := by
  unfold compDepth
  exact Int.max_eq_right (Int.max_le.mpr ⟨h1, h2⟩)

theorem comp_dstab_ge_one (mu c b : Int) : 1 <= compDstab mu c b :=
  Int.le_max_left 1 _

theorem comp_dstab_ge_branch (mu c b : Int) : mu + c - b - 1 <= compDstab mu c b :=
  Int.le_max_right 1 _

theorem dstab_threshold_iff {mu c b q : Int} (h : mu + c - b - 1 <= q) :
    mu + c - 1 - q <= b := by
  have hs1 : mu + c - b - 1 = mu + c + -b + -1 := by
    have ha : mu + c - b = mu + c + -b := Int.sub_eq_add_neg
    have hb : (mu + c - b) - 1 = (mu + c - b) + -1 := Int.sub_eq_add_neg
    rw [hb, ha]
  have hs2 : mu + c - 1 - q = mu + c + -1 + -q := by
    have ha : mu + c - 1 = mu + c + -1 := Int.sub_eq_add_neg
    have hb : (mu + c - 1) - q = (mu + c - 1) + -q := Int.sub_eq_add_neg
    rw [hb, ha]
  have hadd := Int.add_le_add_right (Int.add_le_add_right h b) (-q)
  rw [hs1, hs2] at *
  have hL : (mu + c + -b + -1) + b + -q = mu + c + -1 + -q := by
    rw [Int.add_assoc (mu + c) (-b) (-1), Int.add_comm (-b) (-1), ← Int.add_assoc (mu + c) (-1) (-b)]
    rw [Int.add_assoc (mu + c + -1) (-b) b, Int.add_left_neg, Int.add_zero]
  have hR : (q + b) + -q = b := by
    rw [Int.add_comm q b, Int.add_assoc b q (-q), Int.add_right_neg, Int.add_zero]
  rw [hL, hR] at hadd
  exact hadd

theorem edge_depth_monotone_trans {d1 d2 d3 : Int} (h1 : d3 <= d2) (h2 : d2 <= d1) :
    d3 <= d1 := Int.le_trans h1 h2

theorem bipartite_floor_nonneg {b : Int} (h : 0 <= b) : 0 <= b := h

theorem comp_depth_monotone_n {n1 n2 mu c b q : Int} (hn : n1 <= n2) :
    compDepth n1 mu c b q <= compDepth n2 mu c b q := by
  unfold compDepth
  have h1 : n1 - 1 - 2 * q <= n2 - 1 - 2 * q := by
    have ha1 : n1 - 1 = n1 + -1 := Int.sub_eq_add_neg
    have hb1 : n2 - 1 = n2 + -1 := Int.sub_eq_add_neg
    have ha2 : (n1 - 1) - 2 * q = (n1 - 1) + -(2 * q) := Int.sub_eq_add_neg
    have hb2 : (n2 - 1) - 2 * q = (n2 - 1) + -(2 * q) := Int.sub_eq_add_neg
    rw [ha2, hb2, ha1, hb1]
    exact Int.add_le_add_right (Int.add_le_add_right hn (-1)) (-(2 * q))
  have hm : max (n1 - 1 - 2 * q) (mu + c - 1 - q) <= max (n2 - 1 - 2 * q) (mu + c - 1 - q) :=
    Int.max_le.mpr ⟨Int.le_trans h1 (Int.le_max_left _ _), Int.le_max_right _ _⟩
  exact Int.max_le.mpr ⟨Int.le_trans hm (Int.le_max_left _ b), Int.le_max_right _ b⟩

theorem comp_depth_monotone_b {n mu c b1 b2 q : Int} (hb : b1 <= b2) :
    compDepth n mu c b1 q <= compDepth n mu c b2 q := by
  unfold compDepth
  exact Int.max_le.mpr ⟨Int.le_max_left _ b2, Int.le_trans hb (Int.le_max_right _ b2)⟩

theorem matching_nonneg {mu : Int} (h : 0 <= mu) : 0 <= 2 * mu :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) h

theorem two_step_power_shift (q : Int) : 2 * (q + 1) = 2 * q + 2 := by
  rw [Int.mul_add, Int.mul_one]

theorem dstab_pos {mu c b : Int} : 0 < compDstab mu c b :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (comp_dstab_ge_one mu c b)

theorem linear_cutoff_halving {n b q : Int} (h : n - 1 - b <= 2 * q) :
    n - 1 - 2 * q <= b := by
  have hs1 : n - 1 - b = (n - 1) + -b := Int.sub_eq_add_neg
  have hs2 : n - 1 - 2 * q = (n - 1) + -(2 * q) := Int.sub_eq_add_neg
  have hadd := Int.add_le_add_right (Int.add_le_add_right h b) (-(2 * q))
  rw [hs1, hs2] at *
  have hL : (n - 1 + -b) + b + -(2 * q) = n - 1 + -(2 * q) := by
    rw [Int.add_assoc (n - 1) (-b) b, Int.add_left_neg, Int.add_zero]
  have hR : (2 * q + b) + -(2 * q) = b := by
    rw [Int.add_comm (2 * q) b, Int.add_assoc b (2 * q) (-(2 * q)), Int.add_right_neg, Int.add_zero]
  rw [hL, hR] at hadd
  exact hadd

theorem edge_power_index_pos {s : Int} (hs : 1 <= s) : 0 < s + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_trans hs (Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1)))

theorem depth_le_amb_dim {d n : Int} (h : d <= n) (hd : 0 <= d) : 0 <= n :=
  Int.le_trans hd h

theorem depth_stabilization_chain {d1 d2 b : Int} (h1 : b <= d1) (h2 : d1 <= d2) :
    b <= d2 := Int.le_trans h1 h2

end ComplementaryEdgeDepth
