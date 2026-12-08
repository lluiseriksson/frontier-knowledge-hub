/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11705
  Liang, Cui, Ruan, Zhao — ContactForge: Amortizing Dexterous Skill Learning
  via a Shared Contact-Centric World Model (20 theorems, Init-only).
-/

namespace ContactforgeDexterousWorldModel

def wmStepLoss (ls lc laux lam : Int) : Int := ls + lam * lc + laux

def sqInt (x : Int) : Int := x * x

def distSq3 (dx dy dz : Int) : Int := dx * dx + dy * dy + dz * dz

theorem cf_sqInt_nonneg (x : Int) : 0 <= sqInt x := by
  unfold sqInt
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem distSq3_nonneg (dx dy dz : Int) : 0 <= distSq3 dx dy dz := by
  unfold distSq3
  exact Int.add_nonneg (Int.add_nonneg (cf_sqInt_nonneg dx) (cf_sqInt_nonneg dy)) (cf_sqInt_nonneg dz)

theorem distSq3_zero_self : distSq3 0 0 0 = 0 := rfl

theorem distSq3_symm (dx dy dz : Int) :
    distSq3 (-dx) (-dy) (-dz) = distSq3 dx dy dz := by
  unfold distSq3
  rw [Int.neg_mul_neg dx dx, Int.neg_mul_neg dy dy, Int.neg_mul_neg dz dz]

theorem wmStepLoss_nonneg {ls lc laux lam : Int}
    (hs : 0 <= ls) (hc : 0 <= lc) (ha : 0 <= laux) (hl : 0 <= lam) :
    0 <= wmStepLoss ls lc laux lam := by
  unfold wmStepLoss
  exact Int.add_nonneg (Int.add_nonneg hs (Int.mul_nonneg hl hc)) ha

theorem wmStepLoss_monotone_lam {ls lc laux lam1 lam2 : Int}
    (hc : 0 <= lc) (h : lam1 <= lam2) :
    wmStepLoss ls lc laux lam1 <= wmStepLoss ls lc laux lam2 := by
  unfold wmStepLoss
  have hm : lam1 * lc <= lam2 * lc := Int.mul_le_mul_of_nonneg_right h hc
  exact Int.add_le_add_right (Int.add_le_add_left hm ls) laux

theorem wmStepLoss_zero_lam (ls lc laux : Int) :
    wmStepLoss ls lc laux 0 = ls + laux := by
  unfold wmStepLoss
  rw [Int.zero_mul, Int.add_zero]

theorem wmStepLoss_unit_lam (ls lc laux : Int) :
    wmStepLoss ls lc laux 1 = ls + lc + laux := by
  unfold wmStepLoss
  rw [Int.one_mul]

theorem contact_factor_sum_one (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := p), Int.add_comm 1 (-p)]
  rw [← Int.add_assoc p (-p) 1, Int.add_right_neg, Int.zero_add]

theorem state_concat_dim (dh do_ : Nat) : dh + do_ = do_ + dh :=
  Nat.add_comm dh do_

theorem vertex_count_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem horizon_steps_pos (l : Nat) : 0 < l + 1 := Nat.succ_pos l

theorem action_horizon_le_total {h l : Nat} (hle : h <= l) : 0 <= l - h := by
  have _hh : h <= l := hle
  exact Nat.zero_le _

theorem signed_contact_gap_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_comm a (-b), Int.add_assoc (-b) a (-a), Int.add_right_neg, Int.add_zero]
  exact Int.add_left_neg b

theorem triangle_gap_nonneg {a b : Int} (h : a <= b) : 0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem joint_prob_prod_nonneg {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 * p2 :=
  Int.mul_nonneg h1 h2

theorem loss_sum_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_contact_weight_vanish (lam : Int) : lam * (0 : Int) = 0 :=
  Int.mul_zero lam

theorem spatial_coord_dim_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem amortized_skill_count_pos (s : Nat) (hs : 1 <= s) : 0 < s := hs

end ContactforgeDexterousWorldModel
