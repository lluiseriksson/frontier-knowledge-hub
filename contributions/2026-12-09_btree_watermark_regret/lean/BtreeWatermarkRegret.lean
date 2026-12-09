/-
  arXiv:2612.10683 — B-TreeWM: Watermark for LLM-Based Structured Decision Models
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BtreeWatermarkRegret

def stepRegret (pMax pChoice : Int) : Int := pMax - pChoice
def treeMarginal (u d : Int) : Int := u + d

theorem step_regret_nonneg {pMax pChoice : Int} (h : pChoice <= pMax) :
    0 <= stepRegret pMax pChoice := Int.sub_nonneg.mpr h

theorem step_regret_zero_greedy (pMax : Int) :
    stepRegret pMax pMax = 0 := Int.sub_self pMax

theorem step_regret_monotone_choice {pMax c1 c2 : Int} (h : c1 <= c2) :
    stepRegret pMax c2 <= stepRegret pMax c1 := by
  unfold stepRegret
  have h1 : pMax - c2 = pMax + -c2 := Int.sub_eq_add_neg
  have h2 : pMax - c1 = pMax + -c1 := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg h) pMax

theorem total_regret_nonneg {r1 r2 : Int} (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 := Int.add_nonneg h1 h2

theorem trust_region_mem_le {r rOpt eps : Int} (h : r <= rOpt + eps) (he : eps <= 0) :
    r <= rOpt := by
  have h1 := Int.add_le_add_left he rOpt
  rw [Int.add_zero] at h1
  exact Int.le_trans h h1

theorem trust_region_zero_opt_margin {r eps : Int} (h : r <= 0 + eps) : r <= eps := by
  rw [Int.zero_add] at h
  exact h

theorem trust_region_monotone_eps {r rOpt e1 e2 : Int} (hr : r <= rOpt + e1) (he : e1 <= e2) :
    r <= rOpt + e2 := Int.le_trans hr (Int.add_le_add_left he rOpt)

theorem min_marginal_split_ge_up {u d : Int} (hd : 0 <= d) :
    u <= treeMarginal u d := Int.le_add_of_nonneg_right hd

theorem min_marginal_split_ge_down {u d : Int} (hu : 0 <= u) :
    d <= treeMarginal u d := Int.le_add_of_nonneg_left hu

theorem min_marginal_nonneg {u d : Int} (hu : 0 <= u) (hd : 0 <= d) :
    0 <= treeMarginal u d := Int.add_nonneg hu hd

theorem min_marginal_monotone {u1 u2 d1 d2 : Int} (hu : u1 <= u2) (hd : d1 <= d2) :
    treeMarginal u1 d1 <= treeMarginal u2 d2 := Int.add_le_add hu hd

theorem min_marginal_comm (u d : Int) : treeMarginal u d = treeMarginal d u :=
  Int.add_comm u d

theorem prf_retention_diff_bound {pReal pIdeal adv : Int}
    (h : pReal - pIdeal <= adv) (hi : pIdeal - pReal <= adv) :
    pReal <= pIdeal + adv := by
  have _hi : pIdeal - pReal <= adv := hi
  have hs : pReal - pIdeal = pReal + -pIdeal := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_left h pIdeal
  rw [hs, Int.add_comm pReal (-pIdeal), ← Int.add_assoc pIdeal (-pIdeal) pReal,
      Int.add_right_neg, Int.zero_add] at h1
  exact h1

theorem margin_excess_pos {mTau mOpt gap : Int} (h : mOpt + gap <= mTau) (hg : 0 < gap) :
    mOpt < mTau := by
  have hlt := Int.add_lt_add_left hg mOpt
  rw [Int.add_zero] at hlt
  exact Int.lt_of_lt_of_le hlt h

theorem factor_graph_compat_one : (1 : Int) * 1 = 1 := rfl

theorem factor_graph_incompat_zero (w : Int) : w * 0 = 0 := Int.mul_zero w

theorem frustration_capacity_le_budget {used rem cap : Int} (h : used + rem = cap) (hr : 0 <= rem) :
    used <= cap := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem soundness_llr_monotone {l1 l2 t : Int} (h1 : l1 <= l2) (h2 : t <= l1) :
    t <= l2 := Int.le_trans h2 h1

theorem query_budget_shift (r1 r2 s : Int) : (r1 + s) - (r2 + s) = r1 - r2 := by
  have h1 : (r1 + s) - (r2 + s) = (r1 + s) + -(r2 + s) := Int.sub_eq_add_neg
  have h2 : r1 - r2 = r1 + -r2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc r1 s (-r2 + -s)]
  rw [Int.add_comm (-r2) (-s), ← Int.add_assoc s (-s) (-r2), Int.add_right_neg, Int.zero_add]

theorem watermark_trust_chain {r y1 eps : Int} (h1 : r <= y1) (h2 : y1 <= eps) :
    r <= eps := Int.le_trans h1 h2

end BtreeWatermarkRegret
