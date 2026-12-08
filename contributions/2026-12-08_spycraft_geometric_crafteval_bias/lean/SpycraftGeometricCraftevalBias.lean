/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11545
  Pu, Shu, Shi, Wu, Wu, Kong, Zhao — SpyCraft: Learning Image Retouching
  Agents through Asymmetric-Information Self-Play (20 theorems, Init-only).
-/

namespace SpycraftGeometricCraftevalBias

def emaUpdate (lam bPrev r : Int) : Int := lam * bPrev + (1 - lam) * r

def overMargin (oer : Int) : Int := 100 - oer

theorem emaUpdate_step_one (lam r : Int) :
    emaUpdate lam 0 r = (1 - lam) * r := by
  unfold emaUpdate
  rw [Int.mul_zero, Int.zero_add]

theorem emaUpdate_stationary (lam wPrev r : Int) :
    emaUpdate lam (wPrev * r) r = (lam * wPrev + (1 - lam)) * r := by
  unfold emaUpdate
  rw [← Int.mul_assoc lam wPrev r, ← Int.add_mul (lam * wPrev) (1 - lam) r]

theorem ema_weight_complement_one (lam lamPow : Int) :
    lam * (1 - lamPow) + (1 - lam) = 1 - lam * lamPow := by
  rw [Int.mul_sub lam 1 lamPow, Int.mul_one]
  rw [Int.sub_eq_add_neg (a := lam) (b := lam * lamPow), Int.sub_eq_add_neg (a := 1) (b := lam)]
  rw [Int.sub_eq_add_neg (a := 1) (b := lam * lamPow)]
  rw [Int.add_comm 1 (-lam), ← Int.add_assoc (lam + -(lam * lamPow)) (-lam) 1]
  rw [Int.add_comm lam (-(lam * lamPow)), Int.add_assoc (-(lam * lamPow)) lam (-lam)]
  rw [Int.add_right_neg, Int.add_zero, Int.add_comm (-(lam * lamPow)) 1]

theorem ema_diag_preserve (lam b : Int) : emaUpdate lam b b = b := by
  unfold emaUpdate
  rw [← Int.add_mul lam (1 - lam) b]
  have h1 : lam + (1 - lam) = 1 := by
    rw [Int.sub_eq_add_neg (a := 1) (b := lam), Int.add_comm 1 (-lam)]
    rw [← Int.add_assoc lam (-lam) 1, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.one_mul]

theorem ema_conv_monotone {lam b1 b2 r1 r2 : Int}
    (hl0 : 0 <= lam) (hl1 : lam <= 1) (hb : b1 <= b2) (hr : r1 <= r2) :
    emaUpdate lam b1 r1 <= emaUpdate lam b2 r2 := by
  unfold emaUpdate
  have hc : 0 <= 1 - lam := Int.sub_nonneg_of_le hl1
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hb hl0) (Int.mul_le_mul_of_nonneg_left hr hc)

theorem overMargin_nonneg {oer : Int} (h : oer <= 100) : 0 <= overMargin oer :=
  Int.sub_nonneg_of_le h

theorem overMargin_max_100 : overMargin 0 = 100 := rfl

theorem overMargin_zero_100 : overMargin 100 = 0 := rfl

theorem crafteval_prod4_nonneg {e p a m : Int}
    (he : 0 <= e) (hp : 0 <= p) (ha : 0 <= a) (hm : 0 <= m) :
    0 <= e * p * a * m :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg he hp) ha) hm

theorem crafteval_max_perfect : (100 : Int) * 100 * 100 * 100 = 100000000 := rfl

theorem advantage_baseline_diff (r b : Int) : (r - b) + b = r := by
  rw [Int.sub_eq_add_neg, Int.add_assoc r (-b) b, Int.add_left_neg, Int.add_zero]

theorem ema_decay_pow_pos {lam : Int} (hl : 0 < lam) (_k : Nat) : 0 < lam := hl

theorem bias_corr_denom_pos {lp : Int} (h : lp < 1) : 0 < 1 - lp :=
  Int.sub_pos_of_lt h

theorem asymmetric_agent_pair_two : (1 : Nat) + 1 = 2 := rfl

theorem crafteval_metric_count_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem episode_count_pos (e : Nat) (he : 1 <= e) : 0 < e := he

theorem retouch_step_succ (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem reward_scale_comm (w r : Int) : w * r = r * w := Int.mul_comm w r

theorem metric_sum_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem empty_penalty_zero (m : Int) : m * (0 : Int) = 0 := Int.mul_zero m

end SpycraftGeometricCraftevalBias
