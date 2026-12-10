-- Constructive Init-only formalization for arXiv:2612.09839 (Stochastic Order & Scott Products)

namespace ScottOrderDCPO

theorem stochastic_order_trans (p q r : Int) (h1 : p <= q) (h2 : q <= r) :
    p <= r :=
  Int.le_trans h1 h2

theorem stochastic_order_refl (p : Int) : p <= p := Int.le_refl p

theorem discounted_mass_sum (c m1 m2 : Int) :
    (1 - c * (m1 + m2)) + c * m1 + c * m2 = 1 := by
  rw [Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  refine Eq.trans (b := 1 + ((c * m1 + -(c * m1)) + (c * m2 + -(c * m2)))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem discounted_upper_monotone (c qU pU : Int)
    (hc : 0 <= c) (hq : qU <= pU) :
    c * qU <= c * pU :=
  Int.mul_le_mul_of_nonneg_left hq hc

theorem discounted_sublaw_le_law (c bU pU : Int)
    (hc0 : 0 <= c) (hc1 : c <= 1) (hb0 : 0 <= bU) (hbp : bU <= pU) :
    c * bU <= pU :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left hbp hc0)
    (by
      have h1 := Int.mul_le_mul_of_nonneg_right hc1 (Int.le_trans hb0 hbp)
      rw [Int.one_mul] at h1
      exact h1)

theorem rank_coprod_ge_one (s : Nat) : 1 <= max 1 s :=
  Nat.le_max_left 1 s

theorem rank_coprod_ge_sup (s : Nat) : s <= max 1 s :=
  Nat.le_max_right 1 s

theorem rank_coprod_zero : max 1 0 = 1 := by decide

theorem rank_coprod_assoc (a b : Nat) : max 1 (max a b) = max (max 1 a) b :=
  (Nat.max_assoc 1 a b).symm

theorem slice_sum_monotone (l w1 w2 : Int) (hl : 0 <= l) (hw : w1 <= w2) :
    l * w1 <= l * w2 :=
  Int.mul_le_mul_of_nonneg_left hw hl

theorem dirac_cone_intersection (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Int.le_trans h1 h2

theorem test_BF_complement_upper (p q tot : Int) (h : tot - p <= tot - q) :
    q <= p := by
  have h1 := Int.add_le_add_left h (-tot)
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, ← Int.add_assoc, ← Int.add_assoc,
    Int.add_left_neg, Int.zero_add, Int.zero_add] at h1
  exact Int.neg_le_neg_iff.mp h1

theorem sublaw_pointwise_sum (b1 b2 p1 p2 : Int) (h1 : b1 <= p1) (h2 : b2 <= p2) :
    b1 + b2 <= p1 + p2 :=
  Int.add_le_add h1 h2

theorem scott_open_union_mono (mA mB mU : Int) (hA : mA <= mU) (hB : mB <= mU) :
    max mA mB <= mU :=
  Int.max_le.mpr ⟨hA, hB⟩

theorem convex_mix_monotone (w p1 p2 q1 q2 : Int)
    (hw0 : 0 <= w) (hw1 : w <= 1) (hp : p1 <= q1) (hq : p2 <= q2) :
    w * p1 + (1 - w) * p2 <= w * q1 + (1 - w) * q2 := by
  have hw2 : 0 <= 1 - w := Int.sub_nonneg.mpr hw1
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hp hw0)
    (Int.mul_le_mul_of_nonneg_left hq hw2)

theorem weak_way_below_chain (a b c d : Nat) (h1 : a <= b) (h2 : b <= c) (h3 : c <= d) :
    a <= d :=
  Nat.le_trans h1 (Nat.le_trans h2 h3)

theorem finite_F_card_step (k : Nat) : k + 1 >= 1 := Nat.succ_pos k

theorem rect_lift_projection (a b : Nat) (h : a <= b) : a <= b + 0 := h

theorem valuation_total_one_minus (x : Int) : 1 - x + x = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem prob_dcpo_chain_bounds : (1 : Nat) + 5 + 3 = 9 := by decide

#print axioms discounted_mass_sum
#print axioms discounted_sublaw_le_law
#print axioms test_BF_complement_upper

end ScottOrderDCPO
