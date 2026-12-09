/-
  arXiv:2612.10729 — Optimal Non-Adaptive Prophet Inequalities for Laminar Matroids
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LaminarProphetOcrs

def exAnteTwo (w1 x1 w2 x2 : Int) : Int := w1 * x1 + w2 * x2
def ocrsAlgTwo (m1 w1 x1 m2 w2 x2 : Int) : Int := m1 * (w1 * x1) + m2 * (w2 * x2)
def headroom (alpha : Int) : Int := 1 - 2 * alpha

theorem ex_ante_add_two (w1 x1 w2 x2 : Int) :
    exAnteTwo w1 x1 w2 x2 = w1 * x1 + w2 * x2 := rfl

theorem ocrs_select_lb {m w x alpha : Int} (hm : alpha <= m) (hwx : 0 <= w * x) :
    alpha * (w * x) <= m * (w * x) :=
  Int.mul_le_mul_of_nonneg_right hm hwx

theorem ocrs_agg_two {m1 m2 w1 x1 w2 x2 alpha : Int}
    (h1 : alpha <= m1) (h2 : alpha <= m2)
    (hw1 : 0 <= w1 * x1) (hw2 : 0 <= w2 * x2) :
    alpha * exAnteTwo w1 x1 w2 x2 <= ocrsAlgTwo m1 w1 x1 m2 w2 x2 := by
  unfold exAnteTwo ocrsAlgTwo
  rw [Int.mul_add]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hw1) (Int.mul_le_mul_of_nonneg_right h2 hw2)

theorem ocrs_agg_three {m1 m2 m3 r1 r2 r3 alpha : Int}
    (h1 : alpha <= m1) (h2 : alpha <= m2) (h3 : alpha <= m3)
    (hr1 : 0 <= r1) (hr2 : 0 <= r2) (hr3 : 0 <= r3) :
    alpha * (r1 + r2 + r3) <= m1 * r1 + m2 * r2 + m3 * r3 := by
  rw [Int.mul_add, Int.mul_add]
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hr1) (Int.mul_le_mul_of_nonneg_right h2 hr2))
    (Int.mul_le_mul_of_nonneg_right h3 hr3)

theorem prefix_split_conserved (a o t : Int) (h : t = a + o) :
    t - a = o := by
  rw [h, Int.add_comm a o, Int.add_sub_cancel]

theorem prefix_in_le_total {a o : Int} (ho : 0 <= o) : a <= a + o :=
  Int.le_add_of_nonneg_right ho

theorem prefix_out_le_total {a o : Int} (ha : 0 <= a) : o <= a + o :=
  Int.le_add_of_nonneg_left ha

theorem capped_headroom_pos {g r alpha : Int} (_hr : 0 < r) (hlt : g < r * headroom alpha) :
    g < r * (1 - 2 * alpha) := hlt

theorem capped_headroom_add_pos {g r alpha : Int} (h : g < r * (1 - 2 * alpha)) :
    2 * (r * alpha) + g < r := by
  have hrhs : r * (1 - 2 * alpha) = r - 2 * (r * alpha) := by
    rw [Int.mul_sub, Int.mul_one, ← Int.mul_assoc, Int.mul_comm r 2, Int.mul_assoc]
  have h1 : g < r - 2 * (r * alpha) := by rw [← hrhs]; exact h
  have hsub : 2 * (r * alpha) + (r - 2 * (r * alpha)) = r := by
    have hs : r - 2 * (r * alpha) = r + -(2 * (r * alpha)) := Int.sub_eq_add_neg
    rw [hs, Int.add_comm r (-(2 * (r * alpha))), ← Int.add_assoc (2 * (r * alpha)) (-(2 * (r * alpha))) r, Int.add_right_neg, Int.zero_add]
  have h2 := Int.add_lt_add_left h1 (2 * (r * alpha))
  rw [hsub] at h2
  exact h2

theorem capped_headroom_nonneg {alpha : Int} (h : 2 * alpha <= 1) :
    0 <= headroom alpha := Int.sub_nonneg.mpr h

theorem ratio_comp_split (a b : Int) (h : a + b = 1) : 1 - 2 * a = b - a := by
  have h1 : (a + b) - 2 * a = b - a := by
    have h2a : 2 * a = a + a := by
      have h11 : (2 : Int) = 1 + 1 := rfl
      rw [h11, Int.add_mul, Int.one_mul]
    rw [h2a]
    have hs1 : (a + b) - (a + a) = (a + b) + -(a + a) := Int.sub_eq_add_neg
    have hs2 : b - a = b + -a := Int.sub_eq_add_neg
    rw [hs1, hs2, Int.neg_add]
    rw [Int.add_comm a b, ← Int.add_assoc, Int.add_assoc b a (-a), Int.add_right_neg, Int.add_zero]
  rw [h] at h1
  exact h1

theorem half_alpha_bound {x : Int} (h : 2 * x <= 1) : x + x <= 1 := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul] at h
  exact h

theorem slack_balance_exact (w v h r : Int) (hbal : w + (v - h) = r) :
    w + v = r + h := by
  have hs : v - h = v + -h := Int.sub_eq_add_neg
  rw [hs, ← Int.add_assoc] at hbal
  have heq : (w + v + -h) + h = r + h := congrArg (fun z => z + h) hbal
  rw [Int.add_assoc (w + v) (-h) h, Int.add_left_neg, Int.add_zero] at heq
  exact heq

theorem slack_overflow_nonneg {v h : Int} (hv : h <= v) : 0 <= v - h :=
  Int.sub_nonneg.mpr hv

theorem slack_base_le_r {w ov r : Int} (hov : 0 <= ov) (hsum : w + ov = r) :
    w <= r := by
  rw [← hsum]
  exact Int.le_add_of_nonneg_right hov

theorem laminar_parent_cap_mono {cChild cPar s : Int}
    (hCap : cChild <= cPar) (hs : s <= cChild) :
    s <= cPar := Int.le_trans hs hCap

theorem reward_weight_scale_mono {w1 w2 x : Int} (hw : w1 <= w2) (hx : 0 <= x) :
    w1 * x <= w2 * x := Int.mul_le_mul_of_nonneg_right hw hx

theorem alpha_monotone_gap {a1 a2 r : Int} (ha : a1 <= a2) (hr : 0 <= r) :
    a1 * r <= a2 * r := Int.mul_le_mul_of_nonneg_right ha hr

theorem ocrs_min_margin_lift {m1 m2 r : Int} (hm : m1 <= m2) (hr : 0 <= r) :
    m1 * r <= m2 * r := Int.mul_le_mul_of_nonneg_right hm hr

theorem prophet_two_stage_chain {opt ex alg alpha : Int}
    (h1 : opt <= ex) (h2 : alpha * ex <= alg) (ha : 0 <= alpha) :
    alpha * opt <= alg :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left h1 ha) h2

end LaminarProphetOcrs
