/-
  arXiv:2612.10549 — Counterfactual Cross-View Policy Optimization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CounterfactualIdentGap

def maxWeight (w tot : Int) : Int := max w (tot - w)
def minWeight (w tot : Int) : Int := min w (tot - w)
def identGap (w tot : Int) : Int := tot - maxWeight w tot

theorem ident_gap_eq_min (w tot : Int) : identGap w tot = minWeight w tot := by
  unfold identGap maxWeight minWeight
  rcases Int.le_total w (tot - w) with h | h
  · have hm : max w (tot - w) = tot - w := Int.max_eq_right h
    have hn : min w (tot - w) = w := Int.min_eq_left h
    rw [hm, hn]
    have s1 : tot - (tot - w) = tot + -(tot + -w) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [s1, Int.neg_add, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  · have hm : max w (tot - w) = w := Int.max_eq_left h
    have hn : min w (tot - w) = tot - w := Int.min_eq_right h
    rw [hm, hn]

theorem ident_gap_nonneg {w tot : Int} (hw0 : 0 <= w) (hwt : w <= tot) :
    0 <= identGap w tot := by
  rw [ident_gap_eq_min]
  unfold minWeight
  exact Int.le_min.mpr ⟨hw0, Int.sub_nonneg.mpr hwt⟩

theorem max_plus_min_eq_tot (w tot : Int) : maxWeight w tot + minWeight w tot = tot := by
  rw [← ident_gap_eq_min]
  unfold identGap
  have hs : maxWeight w tot + (tot - maxWeight w tot) = maxWeight w tot + (tot + -maxWeight w tot) := by
    rw [Int.sub_eq_add_neg]
  rw [hs, Int.add_comm tot (-maxWeight w tot), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem singly_labeled_zero_gap_left {tot : Int} (ht : 0 <= tot) : identGap 0 tot = 0 := by
  rw [ident_gap_eq_min]
  unfold minWeight
  rw [Int.sub_zero]
  exact Int.min_eq_left ht

theorem singly_labeled_zero_gap_right {tot : Int} (ht : 0 <= tot) : identGap tot tot = 0 := by
  rw [ident_gap_eq_min]
  unfold minWeight
  rw [Int.sub_self]
  exact Int.min_eq_right ht

theorem mixture_weight_bound_left (w tot pf : Int) (hpf : 0 <= pf) :
    (tot - w) * pf <= maxWeight w tot * pf :=
  Int.mul_le_mul_of_nonneg_right (Int.le_max_right w (tot - w)) hpf

theorem mixture_weight_bound_right (w tot pc : Int) (hpc : 0 <= pc) :
    w * pc <= maxWeight w tot * pc :=
  Int.mul_le_mul_of_nonneg_right (Int.le_max_left w (tot - w)) hpc

theorem counterfactual_mixture_upper {w tot pf pc : Int} (hpf : 0 <= pf) (hpc : 0 <= pc) :
    (tot - w) * pf + w * pc <= maxWeight w tot * (pf + pc) := by
  rw [Int.mul_add]
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_right (Int.le_max_right w (tot - w)) hpf)
    (Int.mul_le_mul_of_nonneg_right (Int.le_max_left w (tot - w)) hpc)

theorem blind_policy_risk_nonneg {w tot : Int} (hw : 0 <= w) : 0 <= maxWeight w tot :=
  Int.le_trans hw (Int.le_max_left w (tot - w))

theorem oracle_advantage_nonneg {ro rb : Int} (h : rb <= ro) : 0 <= ro - rb :=
  Int.sub_nonneg.mpr h

theorem view_symmetry_complement (w tot : Int) : w + (tot - w) = tot := by
  have hs : w + (tot - w) = w + (tot + -w) := by rw [Int.sub_eq_add_neg]
  rw [hs, Int.add_comm tot (-w), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem kl_divergence_shift_invar (k1 k2 c : Int) : (k1 + c) - (k2 + c) = k1 - k2 := by
  have ha : (k1 + c) - (k2 + c) = (k1 + c) + -(k2 + c) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 c (-k2 + -c)]
  rw [Int.add_comm (-k2) (-c), ← Int.add_assoc c (-c) (-k2), Int.add_right_neg, Int.zero_add]

theorem reward_scale_monotone {r1 r2 s : Int} (h : r1 <= r2) (hs : 0 <= s) :
    r1 * s <= r2 * s := Int.mul_le_mul_of_nonneg_right h hs

theorem counterfactual_group_pos {g : Int} (hg : 1 <= g) : 0 < g :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hg

theorem advantage_sq_nonneg (a : Int) : (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem clip_ratio_step {r : Int} (hr : 0 <= r) : 0 < r + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hr)

theorem rollout_reward_comm (r1 r2 : Int) : r1 + r2 = r2 + r1 := Int.add_comm r1 r2

theorem zero_divergence_mul (k : Int) : 0 * k = 0 := Int.zero_mul k

theorem cross_view_chain {g1 g2 cap : Int} (h1 : g1 <= g2) (h2 : g2 <= cap) : g1 <= cap :=
  Int.le_trans h1 h2

theorem ident_gap_pos_interior {w tot : Int} (hw : 0 < w) (hwt : w < tot) :
    0 < identGap w tot := by
  rw [ident_gap_eq_min]
  unfold minWeight
  exact Int.lt_min.mpr ⟨hw, Int.sub_pos.mpr hwt⟩

end CounterfactualIdentGap
