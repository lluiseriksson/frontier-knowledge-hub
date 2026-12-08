/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11277
  Yang et al. — AgentCR Kendall-Tau Promotion Optimality & Max-Inversion Identities
  (20 theorems, Init-only).
-/

namespace AgentcrKendallPromotion

def maxInvsDouble (n : Int) : Int := n * (n - 1)

def promoSlack (n k : Int) : Int := maxInvsDouble n - 2 * k

theorem maxInvsDouble_zero : maxInvsDouble 0 = 0 := rfl

theorem maxInvsDouble_one : maxInvsDouble 1 = 0 := by
  unfold maxInvsDouble
  rw [Int.sub_self, Int.mul_zero]

theorem maxInvsDouble_two : maxInvsDouble 2 = 2 := rfl

theorem maxInvsDouble_step (n : Int) :
    maxInvsDouble (n + 1) = maxInvsDouble n + 2 * n := by
  unfold maxInvsDouble
  rw [Int.add_sub_cancel, Int.add_mul n 1 n, Int.one_mul, Int.mul_sub n n 1, Int.mul_one]
  rw [Int.two_mul n, @Int.sub_eq_add_neg (n * n) n, Int.add_assoc (n * n) (-n) (n + n)]
  rw [<- Int.add_assoc (-n) n n, Int.add_left_neg, Int.zero_add]

theorem maxInvsDouble_nonneg {n : Int} (hn : 0 <= n) : 0 <= maxInvsDouble n := by
  match Int.decLe 1 n with
  | isTrue h1 =>
    unfold maxInvsDouble
    exact Int.mul_nonneg hn (Int.sub_nonneg_of_le h1)
  | isFalse hnge =>
    have hlt : n + 1 <= 0 + 1 := by rw [Int.zero_add]; exact Int.lt_of_not_ge hnge
    have hn0 : n <= 0 := Int.le_of_add_le_add_right hlt
    have h0 : n = 0 := Int.le_antisymm hn0 hn
    rw [h0]
    exact Int.le_refl 0

theorem maxInvsDouble_mono {n1 n2 : Int} (hn1 : 0 <= n1) (h : n1 <= n2) :
    maxInvsDouble n1 <= maxInvsDouble n2 := by
  match Int.decLe 1 n1 with
  | isTrue h1 =>
    unfold maxInvsDouble
    exact Int.mul_le_mul h (Int.sub_le_sub_right h 1) (Int.sub_nonneg_of_le h1) (Int.le_trans hn1 h)
  | isFalse hnge =>
    have hlt : n1 + 1 <= 0 + 1 := by rw [Int.zero_add]; exact Int.lt_of_not_ge hnge
    have hn0 : n1 <= 0 := Int.le_of_add_le_add_right hlt
    have h0 : n1 = 0 := Int.le_antisymm hn0 hn1
    rw [h0, maxInvsDouble_zero]
    exact maxInvsDouble_nonneg (Int.le_trans hn1 h)

theorem maxInvsDouble_neg_shift (n : Int) : maxInvsDouble (1 - n) = maxInvsDouble n := by
  unfold maxInvsDouble
  have h1n : (1 - n) - 1 = -n := by
    rw [@Int.sub_eq_add_neg (1 - n) 1, @Int.sub_eq_add_neg 1 n]
    rw [Int.add_assoc 1 (-n) (-1), Int.add_comm (-n) (-1), <- Int.add_assoc 1 (-1) (-n), Int.add_right_neg, Int.zero_add]
  rw [h1n, Int.mul_comm (1 - n) (-n), Int.neg_mul n (1 - n), <- Int.mul_neg n (1 - n), @Int.neg_sub 1 n]

theorem promoSlack_top (n : Int) : promoSlack n 0 = maxInvsDouble n := by
  unfold promoSlack
  rw [Int.mul_zero 2, Int.sub_zero]

theorem promoSlack_step (n k : Int) : promoSlack n (k + 1) = promoSlack n k - 2 := by
  unfold promoSlack
  rw [Int.mul_add 2 k 1, Int.mul_one 2]
  rw [@Int.sub_eq_add_neg (maxInvsDouble n) (2 * k + 2), @Int.neg_add (2 * k) 2]
  rw [<- Int.add_assoc (maxInvsDouble n) (-(2 * k)) (-2)]
  rw [<- @Int.sub_eq_add_neg (maxInvsDouble n) (2 * k), <- @Int.sub_eq_add_neg (maxInvsDouble n - 2 * k) 2]

theorem promoSlack_anti_k {n k1 k2 : Int} (hk : k1 <= k2) :
    promoSlack n k2 <= promoSlack n k1 := by
  unfold promoSlack
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) <= 2)) (maxInvsDouble n)

theorem promoSlack_mono_step {n k : Int} (hn : 1 <= n) :
    promoSlack n k <= promoSlack (n + 1) k := by
  unfold promoSlack
  have hs := maxInvsDouble_step n
  have hn2 : 0 <= 2 * n := Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.le_trans (by decide : (0 : Int) <= 1) hn)
  have hle := Int.add_le_add_left hn2 (maxInvsDouble n)
  rw [Int.add_zero, <- hs] at hle
  exact Int.sub_le_sub_right hle (2 * k)

theorem promoSlack_conservation (n k : Int) : promoSlack n k + 2 * k = maxInvsDouble n := by
  unfold promoSlack
  exact Int.sub_add_cancel (maxInvsDouble n) (2 * k)

theorem promoSlack_two_max (n : Int) : maxInvsDouble n >= 0 -> promoSlack n 0 >= 0 := by
  intro h
  rw [promoSlack_top]
  exact h

theorem maxInvsDouble_sq_decomp (n : Int) : maxInvsDouble n = n * n - n := by
  unfold maxInvsDouble
  rw [Int.mul_sub n n 1, Int.mul_one]

theorem maxInvsDouble_add_diag (n : Int) : maxInvsDouble n + n = n * n := by
  rw [maxInvsDouble_sq_decomp]
  exact Int.sub_add_cancel (n * n) n

theorem maxInvsDouble_double_ge_zero (n : Int) :
    0 <= n -> n = 0 \/ 1 <= n := by
  intro h
  match Int.decLe 1 n with
  | isTrue h1 => exact Or.inr h1
  | isFalse hnge =>
    have hlt : n + 1 <= 0 + 1 := by rw [Int.zero_add]; exact Int.lt_of_not_ge hnge
    have hn0 : n <= 0 := Int.le_of_add_le_add_right hlt
    exact Or.inl (Int.le_antisymm hn0 h)

theorem maxInvsDouble_sample4 : maxInvsDouble 4 = 12 := rfl

theorem maxInvsDouble_sample5 : maxInvsDouble 5 = 20 := rfl

theorem promoSlack_sample : promoSlack 5 2 = 16 := rfl

theorem promoSlack_bottom_sample : promoSlack 4 3 = 6 := rfl

end AgentcrKendallPromotion
