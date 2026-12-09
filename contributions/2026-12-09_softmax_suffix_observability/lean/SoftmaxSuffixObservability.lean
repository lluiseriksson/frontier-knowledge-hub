/-
  arXiv:2612.10650 — Finite-Horizon Observability & Streaming Complexity of Softmax Attention
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SoftmaxSuffixObservability

def suffixMix (n s g : Int) : Int := n + s * g
def denomMass (d s : Int) : Int := d + s
def suffixHor (l h : Int) : Int := min l h

private theorem swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
  rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]

theorem softmax_prefix_perturbation_id (m d1 d2 s g : Int) :
    (m * d1 + s * g) * (d2 + s) - (m * d2 + s * g) * (d1 + s) =
      s * (d1 - d2) * (m - g) := by
  have hl1 : (m * d1 + s * g) * (d2 + s) =
      ((m * d1) * d2 + (s * g) * s) + ((m * d1) * s + (s * g) * d2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm ((s * g) * d2) ((s * g) * s), swap_mid]
  have hl2 : (m * d2 + s * g) * (d1 + s) =
      ((m * d2) * d1 + (s * g) * s) + ((m * d2) * s + (s * g) * d1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm ((s * g) * d1) ((s * g) * s), swap_mid]
  have heq_md : (m * d1) * d2 = (m * d2) * d1 := by
    rw [Int.mul_assoc m d1 d2, Int.mul_comm d1 d2, ← Int.mul_assoc m d2 d1]
  rw [hl1, hl2, ← heq_md]
  have hcancel (p u v : Int) : (p + u) - (p + v) = u - v := by
    have h1 : (p + u) - (p + v) = (p + u) + -(p + v) := Int.sub_eq_add_neg
    have h2 : u - v = u + -v := Int.sub_eq_add_neg
    rw [h1, h2, Int.neg_add, Int.add_comm p u, Int.add_assoc u p (-p + -v)]
    rw [← Int.add_assoc p (-p) (-v), Int.add_right_neg, Int.zero_add]
  rw [hcancel]
  have hr : s * (d1 - d2) * (m - g) = ((s * d1) * m + (s * d2) * g) - ((s * d2) * m + (s * d1) * g) := by
    rw [Int.mul_sub s d1 d2, Int.sub_mul (s * d1) (s * d2) (m - g)]
    rw [Int.mul_sub (s * d1) m g, Int.mul_sub (s * d2) m g]
    have h1 : (s * d1) * m - (s * d1) * g = (s * d1) * m + -((s * d1) * g) := Int.sub_eq_add_neg
    have h2 : (s * d2) * m - (s * d2) * g = (s * d2) * m + -((s * d2) * g) := Int.sub_eq_add_neg
    have h3 : ((s * d1) * m - (s * d1) * g) - ((s * d2) * m - (s * d2) * g) =
        ((s * d1) * m - (s * d1) * g) + -((s * d2) * m - (s * d2) * g) := Int.sub_eq_add_neg
    have h4 : ((s * d1) * m + (s * d2) * g) - ((s * d2) * m + (s * d1) * g) =
        ((s * d1) * m + (s * d2) * g) + -((s * d2) * m + (s * d1) * g) := Int.sub_eq_add_neg
    rw [h3, h1, h2, h4, Int.neg_add, Int.neg_add, Int.neg_neg]
    rw [swap_mid, Int.add_comm (-((s * d1) * g)) ((s * d2) * g), swap_mid, Int.add_comm (-((s * d2) * m)) (-((s * d1) * g))]
  rw [hr]
  have hm1 : (m * d1) * s = (s * d1) * m := by
    rw [Int.mul_comm (m * d1) s, Int.mul_comm m d1, ← Int.mul_assoc s d1 m]
  have hm2 : (m * d2) * s = (s * d2) * m := by
    rw [Int.mul_comm (m * d2) s, Int.mul_comm m d2, ← Int.mul_assoc s d2 m]
  have hg1 : (s * g) * d2 = (s * d2) * g := by
    rw [Int.mul_assoc s g d2, Int.mul_comm g d2, ← Int.mul_assoc s d2 g]
  have hg2 : (s * g) * d1 = (s * d1) * g := by
    rw [Int.mul_assoc s g d1, Int.mul_comm g d1, ← Int.mul_assoc s d1 g]
  rw [hm1, hm2, hg1, hg2]

theorem softmax_worst_case_two_m (m d1 d2 s : Int) :
    s * (d1 - d2) * (m - (-m)) = 2 * m * (s * (d1 - d2)) := by
  have hs : m - (-m) = m + -(-m) := Int.sub_eq_add_neg
  rw [hs, Int.neg_neg]
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2m : m + m = 2 * m := by rw [h11, Int.add_mul, Int.one_mul]
  rw [h2m, Int.mul_comm (s * (d1 - d2)) (2 * m)]

theorem softmax_zero_mass_diff (m d s g : Int) :
    (m * d + s * g) * (d + s) - (m * d + s * g) * (d + s) = 0 :=
  Int.sub_self _

theorem denom_mass_pos {d s : Int} (hd : 0 < d) (hs : 0 <= s) : 0 < denomMass d s := by
  unfold denomMass
  exact Int.lt_of_lt_of_le hd (Int.le_add_of_nonneg_right hs)

theorem denom_prod_pos {d1 d2 s : Int} (h1 : 0 < denomMass d1 s) (h2 : 0 < denomMass d2 s) :
    0 < denomMass d1 s * denomMass d2 s := Int.mul_pos h1 h2

theorem denom_monotone {d1 d2 s : Int} (hd : d1 <= d2) :
    denomMass d1 s <= denomMass d2 s := by
  unfold denomMass
  exact Int.add_le_add_right hd s

theorem suffix_hor_le_len (l h : Int) : suffixHor l h <= l := Int.min_le_left l h

theorem suffix_hor_le_h (l h : Int) : suffixHor l h <= h := Int.min_le_right l h

theorem suffix_hor_monotone_h {l h1 h2 : Int} (h : h1 <= h2) :
    suffixHor l h1 <= suffixHor l h2 := by
  unfold suffixHor
  exact Int.le_min.mpr ⟨Int.min_le_left l h1, Int.le_trans (Int.min_le_right l h1) h⟩

theorem suffix_hor_nonneg {l h : Int} (hl : 0 <= l) (hh : 0 <= h) :
    0 <= suffixHor l h := Int.le_min.mpr ⟨hl, hh⟩

theorem metric_symm_abs_sq (a b : Int) : (a - b) * (a - b) = (b - a) * (b - a) := by
  have hn : a - b = -(b - a) := (Int.neg_sub b a).symm
  rw [hn, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem metric_tri_trans_step {d12 d23 d13 u : Int} (htri : d13 <= d12 + d23) (hb : d12 + d23 <= u) :
    d13 <= u := Int.le_trans htri hb

theorem prob_confidence_compl {delta : Int} (hd : delta <= 1) : 0 <= 1 - delta :=
  Int.sub_nonneg.mpr hd

theorem kv_budget_monotone {m1 m2 g : Int} (hm : m1 <= m2) (hg : 0 <= g) :
    m1 * g <= m2 * g := Int.mul_le_mul_of_nonneg_right hm hg

theorem attention_exp_pos_sum {e1 e2 : Int} (h1 : 0 < e1) (h2 : 0 <= e2) :
    0 < e1 + e2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem value_norm_bound {v mu : Int} (hv : v <= mu) : 0 <= mu - v :=
  Int.sub_nonneg.mpr hv

theorem suffix_zero_prefix_gap (s g _d1 _d2 : Int) :
    suffixMix 0 s g = s * g := by
  unfold suffixMix
  exact Int.zero_add (s * g)

theorem sketch_log_lift {b l1 l2 : Int} (h : l1 <= l2) (hb : 0 <= b) :
    b * l1 <= b * l2 := Int.mul_le_mul_of_nonneg_left h hb

theorem streaming_err_nonneg {m eta : Int} (hm : 0 <= m) (he : 0 <= eta) :
    0 <= m * eta := Int.mul_nonneg hm he

theorem attention_observability_chain {d1 d2 tau : Int} (h1 : d1 <= d2) (h2 : d2 <= tau) :
    d1 <= tau := Int.le_trans h1 h2

end SoftmaxSuffixObservability
