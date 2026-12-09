/-
  arXiv:2612.10745 — Wallis Continued Fraction Beta Parameterization & Carrier Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace WallisBrounckerCfParam

def beta1Num (u t s : Int) : Int := u + (t - s)
def beta2Num (u t s : Int) : Int := u - (t - s)
def beta4 (u t s : Int) : Int := beta1Num u t s * beta2Num u t s
def cfDen (n : Int) : Int := (2 * n - 1) * (2 * n + 1)

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem diff_sq_mul (a b : Int) : (a + b) * (a - b) = a * a - b * b := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  have hs1 : a * a - a * b = a * a + -(a * b) := Int.sub_eq_add_neg
  have hs2 : a * b - b * b = a * b + -(b * b) := Int.sub_eq_add_neg
  rw [hs1, hs2, Int.add_assoc (a * a) (-(a * b)) (a * b + -(b * b))]
  rw [← Int.add_assoc (-(a * b)) (a * b) (-(b * b)), Int.add_left_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem beta_num_sum (u t s : Int) :
    beta1Num u t s + beta2Num u t s = 2 * u := by
  unfold beta1Num beta2Num
  have p1 : u - (t - s) = u + -(t - s) := Int.sub_eq_add_neg
  rw [p1, Int.add_assoc u (t - s) (u + -(t - s)), Int.add_comm (t - s) (u + -(t - s))]
  rw [Int.add_assoc u (-(t - s)) (t - s), ← Int.add_assoc u u (-(t - s) + (t - s))]
  rw [Int.add_left_neg, Int.add_zero, ← Int.two_mul]

theorem beta_num_diff (u t s : Int) :
    beta1Num u t s - beta2Num u t s = 2 * (t - s) := by
  unfold beta1Num beta2Num
  have p1 : u - (t - s) = u + -(t - s) := Int.sub_eq_add_neg
  have p2 : u + (t - s) - (u + -(t - s)) = (u + (t - s)) + -(u + -(t - s)) := Int.sub_eq_add_neg
  rw [p1, p2, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc u (t - s) (-u + (t - s)), Int.add_comm (t - s) (-u + (t - s))]
  rw [Int.add_assoc (-u) (t - s) (t - s), Int.add_comm (-u) ((t - s) + (t - s))]
  rw [← Int.add_assoc u ((t - s) + (t - s)) (-u), Int.add_comm u ((t - s) + (t - s))]
  rw [Int.add_assoc ((t - s) + (t - s)) u (-u), Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem beta4_closed_form (u t s : Int) :
    beta4 u t s = u * u - (t - s) * (t - s) := by
  unfold beta4 beta1Num beta2Num
  exact diff_sq_mul u (t - s)

theorem beta4_le_max (u t s : Int) : beta4 u t s <= u * u := by
  rw [beta4_closed_form]
  exact Int.sub_le_self (u * u) (sq_nonneg_int (t - s))

theorem beta4_at_diagonal (u s : Int) : beta4 u s s = u * u := by
  rw [beta4_closed_form, Int.sub_self, Int.zero_mul, Int.sub_zero]

theorem beta4_brouncker_value : beta4 2 1 0 = 3 := by decide

theorem beta4_nonneg {u t s : Int} (hlo : -u <= t - s) (hhi : t - s <= u) :
    0 <= beta4 u t s := by
  unfold beta4 beta1Num beta2Num
  have hs1 : 0 <= u + (t - s) := by
    have h := Int.sub_nonneg.mpr hlo
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (t - s) u] at h
    exact h
  exact Int.mul_nonneg hs1 (Int.sub_nonneg.mpr hhi)

theorem beta4_symm_swap (u t s : Int) : beta4 u t s = beta4 u s t := by
  rw [beta4_closed_form, beta4_closed_form]
  have hs : s - t = -(t - s) := (Int.neg_sub t s).symm
  rw [hs, Int.neg_mul_neg]

theorem beta4_shift_invariant (u t s c : Int) :
    beta4 u (t + c) (s + c) = beta4 u t s := by
  unfold beta4 beta1Num beta2Num
  have hd : (t + c) - (s + c) = t - s := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-s) (-c)]
    rw [Int.add_assoc t c (-c + -s), ← Int.add_assoc c (-c) (-s), Int.add_right_neg, Int.zero_add]
    exact (Int.sub_eq_add_neg).symm
  rw [hd]

theorem beta4_pos_of_strict {u t s : Int} (hlo : -u < t - s) (hhi : t - s < u) :
    0 < beta4 u t s := by
  unfold beta4 beta1Num beta2Num
  have hs1 : 0 < u + (t - s) := by
    have h := Int.sub_pos.mpr hlo
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (t - s) u] at h
    exact h
  exact Int.mul_pos hs1 (Int.sub_pos.mpr hhi)

theorem beta4_excess_identity (u t s : Int) :
    u * u - beta4 u t s = (t - s) * (t - s) := by
  rw [beta4_closed_form]
  have h1 : u * u - (u * u - (t - s) * (t - s)) = u * u + -(u * u - (t - s) * (t - s)) := Int.sub_eq_add_neg
  have h2 : (t - s) * (t - s) - u * u = (t - s) * (t - s) + -(u * u) := Int.sub_eq_add_neg
  rw [h1, Int.neg_sub, h2, Int.add_comm ((t - s) * (t - s)) (-(u * u))]
  rw [← Int.add_assoc (u * u) (-(u * u)) ((t - s) * (t - s)), Int.add_right_neg, Int.zero_add]

theorem beta4_scale (k u t s : Int) :
    beta4 (k * u) (k * t) (k * s) = (k * k) * beta4 u t s := by
  rw [beta4_closed_form, beta4_closed_form, ← Int.mul_sub k t s]
  have hs : ∀ a : Int, (k * a) * (k * a) = (k * k) * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, ← Int.mul_assoc k k (a * a)]
  rw [hs u, hs (t - s), ← Int.mul_sub]

theorem cf_den_identity (n : Int) : cfDen n = 4 * (n * n) - 1 := by
  unfold cfDen
  rw [Int.mul_comm (2 * n - 1) (2 * n + 1), diff_sq_mul (2 * n) 1, Int.mul_one]
  have h4 : (2 * n) * (2 * n) = 4 * (n * n) := by
    rw [Int.mul_assoc 2 n (2 * n), ← Int.mul_assoc n 2 n, Int.mul_comm n 2]
    rw [Int.mul_assoc 2 n n, ← Int.mul_assoc 2 2 (n * n)]; rfl
  rw [h4]

theorem cf_den_gap (n : Int) : 4 * (n * n) - cfDen n = 1 := by
  rw [cf_den_identity]
  have h1 : 4 * (n * n) - (4 * (n * n) - 1) = 4 * (n * n) + -(4 * (n * n) - 1) := Int.sub_eq_add_neg
  have h2 : (1 : Int) - 4 * (n * n) = 1 + -(4 * (n * n)) := Int.sub_eq_add_neg
  rw [h1, Int.neg_sub, h2, Int.add_comm (1 : Int) (-(4 * (n * n)))]
  rw [← Int.add_assoc (4 * (n * n)) (-(4 * (n * n))) 1, Int.add_right_neg, Int.zero_add]

theorem cf_den_lt_four_sq (n : Int) : cfDen n < 4 * (n * n) := by
  have hd : 0 < 4 * (n * n) - cfDen n := by
    rw [cf_den_gap]
    exact (by decide : (0 : Int) < 1)
  exact Int.sub_pos.mp hd

theorem cf_den_nonneg {n : Int} (h : 1 <= n) : 0 <= cfDen n := by
  rw [cf_den_identity]
  have hn : 1 <= n * n := by
    have h0 : 0 <= (1 : Int) := by decide
    have hm := Int.mul_le_mul h h h0 (Int.le_trans h0 h)
    rw [Int.one_mul] at hm
    exact hm
  have h4 : (1 : Int) <= 4 * (n * n) := by
    have hm := Int.mul_le_mul_of_nonneg_left hn (by decide : (0 : Int) <= 4)
    rw [Int.mul_one] at hm
    exact Int.le_trans (by decide : (1 : Int) <= 4) hm
  exact Int.sub_nonneg.mpr h4

theorem cf_den_at_one : cfDen 1 = 3 := by decide

theorem cf_den_at_zero : cfDen 0 = -1 := by decide

theorem cf_den_monotone {n1 n2 : Int} (h1 : 0 <= n1) (h12 : n1 <= n2) :
    cfDen n1 <= cfDen n2 := by
  rw [cf_den_identity, cf_den_identity]
  have hn2 : 0 <= n2 := Int.le_trans h1 h12
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul h12 h12 h1 hn2) (by decide : (0 : Int) <= 4)) 1

theorem cf_den_even_neg (n : Int) : cfDen (-n) = cfDen n := by
  rw [cf_den_identity, cf_den_identity, Int.neg_mul_neg]

end WallisBrounckerCfParam
