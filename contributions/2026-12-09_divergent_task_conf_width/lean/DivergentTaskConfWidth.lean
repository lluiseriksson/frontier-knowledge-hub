/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11008
  Makino & Sakai — Anytime Martingale Confidence Width Variance Factor Decay
  (20 theorems, Init-only).
-/

namespace DivergentTaskConfWidth

def envNum (n rho : Int) : Int := n + rho

def envDen (n : Int) : Int := n * n

def stepShrinkGap (n rho : Int) : Int :=
  envNum n rho * envDen (n + 1) - envNum (n + 1) rho * envDen n

def stepShrinkForm (n rho : Int) : Int :=
  n * (n + 1) + rho * (2 * n + 1)

theorem dt_sub_cancel_right (a b c : Int) : (a + c) - (b + c) = a - b := by
  rw [@Int.sub_eq_add_neg (a + c) (b + c), @Int.neg_add b c]
  rw [Int.add_assoc a c (-b + -c), Int.add_comm c (-b + -c)]
  rw [Int.add_assoc (-b) (-c) c, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg a b]

theorem dt_sub_cancel_left (a b c : Int) : (c + a) - (c + b) = a - b := by
  rw [Int.add_comm c a, Int.add_comm c b]
  exact dt_sub_cancel_right a b c

theorem envDen_nonneg (n : Int) : 0 <= envDen n := by
  unfold envDen
  match Int.le_total 0 n with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg n n]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem envDen_pos {n : Int} (hn : 0 < n) : 0 < envDen n := Int.mul_pos hn hn

theorem envNum_nonneg {n rho : Int} (hn : 0 <= n) (hr : 0 <= rho) : 0 <= envNum n rho :=
  Int.add_nonneg hn hr

theorem envNum_pos_left {n rho : Int} (hn : 0 < n) (hr : 0 <= rho) : 0 < envNum n rho :=
  Int.add_pos_of_pos_of_nonneg hn hr

theorem stepShrinkForm_pos {n rho : Int} (hn : 0 < n) (hr : 0 <= rho) :
    0 < stepShrinkForm n rho := by
  unfold stepShrinkForm
  have hn1 : 0 < n + 1 := Int.add_pos hn (by decide)
  have ht1 : 0 < n * (n + 1) := Int.mul_pos hn hn1
  have h2n : 0 <= 2 * n + 1 := Int.add_nonneg (Int.mul_nonneg (by decide) (Int.le_of_lt hn)) (by decide)
  exact Int.add_pos_of_pos_of_nonneg ht1 (Int.mul_nonneg hr h2n)

theorem stepShrinkForm_nonneg {n rho : Int} (hn : 0 <= n) (hr : 0 <= rho) :
    0 <= stepShrinkForm n rho := by
  unfold stepShrinkForm
  have hn1 : 0 <= n + 1 := Int.add_nonneg hn (by decide)
  have h2n : 0 <= 2 * n + 1 := Int.add_nonneg (Int.mul_nonneg (by decide) hn) (by decide)
  exact Int.add_nonneg (Int.mul_nonneg hn hn1) (Int.mul_nonneg hr h2n)

theorem envDen_succ_expand (n : Int) : envDen (n + 1) = n * n + 2 * n + 1 := by
  unfold envDen
  rw [Int.add_mul n 1 (n + 1), Int.mul_add n n 1, Int.one_mul, Int.mul_one]
  rw [<- Int.add_assoc (n * n + n) n 1, Int.add_assoc (n * n) n n, <- Int.two_mul n]

theorem stepShrinkGap_eq_form (n rho : Int) : stepShrinkGap n rho = stepShrinkForm n rho := by
  unfold stepShrinkGap envNum
  rw [envDen_succ_expand]
  unfold envDen stepShrinkForm
  rw [Int.add_mul n rho (n * n + 2 * n + 1)]
  rw [Int.add_mul (n + 1) rho (n * n), Int.add_mul n 1 (n * n), Int.one_mul (n * n)]
  rw [Int.mul_add n (n * n + 2 * n) 1, Int.mul_add n (n * n) (2 * n), Int.mul_one n]
  rw [Int.mul_add rho (n * n + 2 * n) 1, Int.mul_add rho (n * n) (2 * n), Int.mul_one rho]
  have hn2 : n * (2 * n) = 2 * (n * n) := by
    rw [<- Int.mul_assoc n 2 n, Int.mul_comm n 2, Int.mul_assoc 2 n n]
  have hr21 : rho * (2 * n) + rho = rho * (2 * n + 1) := by
    rw [Int.mul_add rho (2 * n) 1, Int.mul_one rho]
  rw [hn2, Int.add_assoc (rho * (n * n)) (rho * (2 * n)) rho, hr21]
  have hL : (n * (n * n) + 2 * (n * n) + n) + (rho * (n * n) + rho * (2 * n + 1)) =
      (n * (n * n) + (2 * (n * n) + n + rho * (2 * n + 1))) + rho * (n * n) := by
    rw [Int.add_assoc (n * (n * n)) (2 * (n * n)) n]
    rw [Int.add_comm (rho * (n * n)) (rho * (2 * n + 1))]
    rw [<- Int.add_assoc (n * (n * n) + (2 * (n * n) + n)) (rho * (2 * n + 1)) (rho * (n * n))]
    rw [Int.add_assoc (n * (n * n)) (2 * (n * n) + n) (rho * (2 * n + 1))]
  rw [hL, dt_sub_cancel_right]
  rw [dt_sub_cancel_left (2 * (n * n) + n + rho * (2 * n + 1)) (n * n) (n * (n * n))]
  rw [Int.add_assoc (2 * (n * n)) n (rho * (2 * n + 1))]
  rw [Int.add_comm (2 * (n * n)) (n + rho * (2 * n + 1))]
  rw [@Int.sub_eq_add_neg ((n + rho * (2 * n + 1)) + 2 * (n * n)) (n * n)]
  rw [Int.add_assoc (n + rho * (2 * n + 1)) (2 * (n * n)) (-(n * n))]
  rw [Int.two_mul (n * n), Int.add_assoc (n * n) (n * n) (-(n * n)), Int.add_right_neg, Int.add_zero]
  rw [Int.mul_add n n 1, Int.mul_one n]
  rw [Int.add_assoc n (rho * (2 * n + 1)) (n * n), Int.add_comm (rho * (2 * n + 1)) (n * n)]
  rw [<- Int.add_assoc n (n * n) (rho * (2 * n + 1)), Int.add_comm n (n * n)]

theorem stepShrinkGap_pos {n rho : Int} (hn : 0 < n) (hr : 0 <= rho) :
    0 < stepShrinkGap n rho := by
  rw [stepShrinkGap_eq_form]
  exact stepShrinkForm_pos hn hr

theorem stepShrinkGap_nonneg {n rho : Int} (hn : 0 <= n) (hr : 0 <= rho) :
    0 <= stepShrinkGap n rho := by
  rw [stepShrinkGap_eq_form]
  exact stepShrinkForm_nonneg hn hr

theorem env_step_strict_decay {n rho : Int} (hn : 0 < n) (hr : 0 <= rho) :
    envNum (n + 1) rho * envDen n < envNum n rho * envDen (n + 1) :=
  Int.sub_pos.mp (stepShrinkGap_pos hn hr)

theorem env_step_le_decay {n rho : Int} (hn : 0 <= n) (hr : 0 <= rho) :
    envNum (n + 1) rho * envDen n <= envNum n rho * envDen (n + 1) :=
  Int.le_of_sub_nonneg (stepShrinkGap_nonneg hn hr)

theorem stepShrinkGap_zero_n (rho : Int) : stepShrinkGap 0 rho = rho := by
  rw [stepShrinkGap_eq_form]
  unfold stepShrinkForm
  rw [Int.zero_mul, Int.zero_add, Int.mul_zero, Int.zero_add, Int.mul_one]

theorem stepShrinkGap_zero_rho (n : Int) : stepShrinkGap n 0 = n * (n + 1) := by
  rw [stepShrinkGap_eq_form]
  unfold stepShrinkForm
  rw [Int.zero_mul, Int.add_zero]

theorem stepShrinkGap_mono_rho {n r1 r2 : Int} (hn : 0 <= n) (hr : r1 <= r2) :
    stepShrinkGap n r1 <= stepShrinkGap n r2 := by
  rw [stepShrinkGap_eq_form, stepShrinkGap_eq_form]
  unfold stepShrinkForm
  have h2n : 0 <= 2 * n + 1 := Int.add_nonneg (Int.mul_nonneg (by decide) hn) (by decide)
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hr h2n) (n * (n + 1))

theorem envNum_mono_n {n1 n2 rho : Int} (hn : n1 <= n2) : envNum n1 rho <= envNum n2 rho :=
  Int.add_le_add_right hn rho

theorem envNum_mono_rho {n r1 r2 : Int} (hr : r1 <= r2) : envNum n r1 <= envNum n r2 :=
  Int.add_le_add_left hr n

theorem logRatio_gt_one {n rho dSq : Int} (hn : 0 < n) (hr : 0 <= rho) (hd : dSq <= 1) :
    rho * dSq < envNum n rho := by
  unfold envNum
  have hm := Int.mul_le_mul_of_nonneg_left hd hr
  rw [Int.mul_one] at hm
  have ha := Int.add_lt_add_of_lt_of_le hn hm
  rw [Int.zero_add] at ha
  exact ha

end DivergentTaskConfWidth
