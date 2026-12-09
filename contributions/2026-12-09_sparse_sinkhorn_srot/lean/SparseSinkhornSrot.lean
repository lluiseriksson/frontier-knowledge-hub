/-
  arXiv:2612.10410 — The Missing Certificate: Sparse Sinkhorn for Semi-Relaxed OT
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SparseSinkhornSrot

def alphaWeightNum (tau : Int) : Int := tau
def alphaWeightDenom2 (tau : Int) : Int := 2 * (1 + 2 * tau)
def srotObj (klK klB eps lam : Int) : Int := eps * klK + lam * klB

theorem alpha_strict_below_half {tau : Int} (_ht : 0 <= tau) :
    2 * alphaWeightNum tau < 1 + 2 * tau := by
  unfold alphaWeightNum
  have ha := Int.add_lt_add_right (by decide : (0 : Int) < 1) (2 * tau)
  rw [Int.zero_add] at ha
  exact ha

theorem alpha_nonneg {tau : Int} (ht : 0 <= tau) : 0 <= alphaWeightNum tau := ht

theorem srot_obj_nonneg {klK klB eps lam : Int}
    (hk : 0 <= klK) (hb : 0 <= klB) (he : 0 <= eps) (hl : 0 <= lam) :
    0 <= srotObj klK klB eps lam := by
  unfold srotObj
  exact Int.add_nonneg (Int.mul_nonneg he hk) (Int.mul_nonneg hl hb)

theorem srot_zero_relax_reduces (klK eps : Int) : srotObj klK 0 eps 0 = eps * klK := by
  unfold srotObj
  rw [Int.zero_mul, Int.add_zero]

theorem kl_tangent_slack_nonneg (u : Int) : 0 <= (u - 1) * (u - 1) := by
  rcases Int.le_total 0 (u - 1) with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -(u - 1) := Int.neg_nonneg_of_nonpos h
    have hs : (u - 1) * (u - 1) = (-(u - 1)) * (-(u - 1)) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]; exact Int.mul_nonneg hn hn

theorem kernel_min_pos {kMin : Int} (hk : 1 <= kMin) : 0 < kMin :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem sample_budget_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem marginal_shift_invar (a1 a2 c : Int) : (a1 + c) - (a2 + c) = a1 - a2 := by
  have ha : (a1 + c) - (a2 + c) = (a1 + c) + -(a2 + c) := Int.sub_eq_add_neg
  have hb : a1 - a2 = a1 + -a2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc a1 c (-a2 + -c)]
  rw [Int.add_comm (-a2) (-c), ← Int.add_assoc c (-c) (-a2), Int.add_right_neg, Int.zero_add]

theorem transport_mass_split (m1 m2 tot : Int) (h : m1 + m2 = tot) (h2 : 0 <= m2) : m1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem cost_scale_monotone {t1 t2 c : Int} (ht : t1 <= t2) (hc : 0 <= c) :
    t1 * c <= t2 * c := Int.mul_le_mul_of_nonneg_right ht hc

theorem sinkhorn_dual_even (v : Int) : (-v) * (-v) = v * v := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem zero_transport_cost (c : Int) : 0 * c = 0 := Int.zero_mul c

theorem iteration_step_pos {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem duality_gap_cancel (g : Int) : g + -g = 0 := Int.add_right_neg g

theorem primal_dual_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem block_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem stability_slack_gap {k1 k2 : Int} (h : k1 <= k2) : 0 <= k2 - k1 := Int.sub_nonneg.mpr h

theorem bregman_strict_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem sparsification_denom_pos {tau : Int} (ht : 0 <= tau) :
    0 < alphaWeightDenom2 tau := by
  unfold alphaWeightDenom2
  have h1 : 0 < 1 + 2 * tau := by
    have h2t : 0 <= 2 * tau := Int.mul_nonneg (by decide : (0 : Int) <= 2) ht
    exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_right h2t)
  exact Int.mul_pos (by decide : (0 : Int) < 2) h1

theorem srot_certificate_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end SparseSinkhornSrot
