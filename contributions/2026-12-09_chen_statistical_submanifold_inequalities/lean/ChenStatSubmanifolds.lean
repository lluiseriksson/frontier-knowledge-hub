-- ChenStatSubmanifolds.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09882

namespace ChenStatSubmanifolds

def chenA2 (n n1 : Int) : Int := n * (n - 1) - n1 * (n1 - 1)

def chenBNum (n k s : Int) : Int := n * n * (n + k - 1 - s)

def wintgenGap18 (k1 k2 k3 : Int) : Int :=
  (k1 + k2 + k3) * (k1 + k2 + k3) - 3 * (k1 * k2 + k2 * k3 + k3 * k1)

def ricciSplitGap (x y : Int) : Int := (x + y) * (x + y) - 4 * (x * y)

theorem chenA2_5_2 : chenA2 5 2 = 18 := rfl

theorem chenBNum_5_1_2 : chenBNum 5 1 2 = 75 := rfl

theorem wintgenGap18_umbilic (k : Int) :
    wintgenGap18 k k k = 0 := by
  dsimp [wintgenGap18]
  have c3 : (3 : Int) = 1 + 1 + 1 := rfl
  simp only [c3, Int.add_mul, Int.mul_add, Int.one_mul]
  rw [Int.sub_self]

theorem wintgenGap18_double_eq_sos (k1 k2 k3 : Int) :
    2 * wintgenGap18 k1 k2 k3 =
      (k1 - k2) * (k1 - k2) + (k2 - k3) * (k2 - k3) + (k3 - k1) * (k3 - k1) := by
  dsimp [wintgenGap18]
  have expSq : ∀ a b : Int, (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := fun a b => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [expSq k1 k2, expSq k2 k3, expSq k3 k1]
  have hs : (k1 + k2 + k3) * (k1 + k2 + k3) =
      (k1 * k1 + k2 * k2 + k3 * k3) + (2 * (k1 * k2) + 2 * (k2 * k3) + 2 * (k3 * k1)) := by
    simp only [Int.add_mul, Int.mul_add]
    have c2 : ∀ u v : Int, u * v + v * u = 2 * (u * v) := fun u v => by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2, Int.add_mul, Int.one_mul, Int.mul_comm v u]
    have h12 := c2 k1 k2
    have h23 := c2 k2 k3
    have h31 := c2 k3 k1
    have ha : k1 * k1 + k2 * k1 + k3 * k1 + (k1 * k2 + k2 * k2 + k3 * k2) + (k1 * k3 + k2 * k3 + k3 * k3) =
        (k1 * k1 + k2 * k2 + k3 * k3) + ((k1 * k2 + k2 * k1) + (k2 * k3 + k3 * k2) + (k3 * k1 + k1 * k3)) := by ac_rfl
    rw [ha, h12, h23, h31]
  rw [hs, Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have c6 : ∀ u : Int, 2 * (3 * u) = 2 * u + 2 * u + 2 * u := fun u => by
    have h3 : (3 : Int) = 1 + 1 + 1 := rfl
    rw [h3, Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
  have d2 : ∀ u : Int, 2 * (2 * u) = 2 * u + 2 * u := fun u => by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, d2, d2, d2]
  have ha2 : 2 * (3 * (k1 * k2 + k2 * k3 + k3 * k1)) =
      (2 * (k1 * k2) + 2 * (k1 * k2) + 2 * (k1 * k2)) +
      (2 * (k2 * k3) + 2 * (k2 * k3) + 2 * (k2 * k3)) +
      (2 * (k3 * k1) + 2 * (k3 * k1) + 2 * (k3 * k1)) := by
    simp only [Int.mul_add, c6]
  have hk2 : ∀ a b : Int, 2 * a * b = 2 * (a * b) := fun a b => Int.mul_assoc 2 a b
  rw [ha2, hk2 k1 k2, hk2 k2 k3, hk2 k3 k1]
  simp only [Int.neg_add]
  have e2 : ∀ u : Int, 2 * u = u + u := fun u => by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  rw [e2 (k1 * k1), e2 (k2 * k2), e2 (k3 * k3)]
  have hb : k1 * k1 + k1 * k1 + (k2 * k2 + k2 * k2) + (k3 * k3 + k3 * k3) +
      (2 * (k1 * k2) + 2 * (k1 * k2) + (2 * (k2 * k3) + 2 * (k2 * k3)) + (2 * (k3 * k1) + 2 * (k3 * k1))) +
      (-(2 * (k1 * k2)) + -(2 * (k1 * k2)) + -(2 * (k1 * k2)) +
       (-(2 * (k2 * k3)) + -(2 * (k2 * k3)) + -(2 * (k2 * k3))) +
       (-(2 * (k3 * k1)) + -(2 * (k3 * k1)) + -(2 * (k3 * k1)))) =
      k1 * k1 + k2 * k2 + -(2 * (k1 * k2)) + (k2 * k2 + k3 * k3 + -(2 * (k2 * k3))) +
        (k3 * k3 + k1 * k1 + -(2 * (k3 * k1))) +
      (2 * (k1 * k2) + -(2 * (k1 * k2))) + (2 * (k1 * k2) + -(2 * (k1 * k2))) +
      (2 * (k2 * k3) + -(2 * (k2 * k3))) + (2 * (k2 * k3) + -(2 * (k2 * k3))) +
      (2 * (k3 * k1) + -(2 * (k3 * k1))) + (2 * (k3 * k1) + -(2 * (k3 * k1))) := by ac_rfl
  rw [hb]
  simp only [Int.add_right_neg, Int.add_zero]

theorem wintgenGap18_double_nonneg (k1 k2 k3 : Int) :
    0 <= 2 * wintgenGap18 k1 k2 k3 := by
  rw [wintgenGap18_double_eq_sos]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (sq_nn (k1 - k2)) (sq_nn (k2 - k3))) (sq_nn (k3 - k1))

theorem ricciSplitGap_factor (x y : Int) :
    ricciSplitGap x y = (x - y) * (x - y) := by
  dsimp [ricciSplitGap]
  have h1 : (x + y) * (x + y) = x * x + y * y + 2 * x * y := by
    simp only [Int.add_mul, Int.mul_add]
    have h2 : 2 * x * y = x * y + y * x := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
    rw [h2]
    ac_rfl
  have h2 : (x - y) * (x - y) = x * x + y * y + -(2 * x * y) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hx : 2 * x * y = x * y + y * x := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm y x]
    rw [hx, Int.neg_add]
    ac_rfl
  rw [h1, h2, Int.sub_eq_add_neg]
  have h4 : 4 * (x * y) = 2 * x * y + 2 * x * y := by
    have c4 : (4 : Int) = 2 + 2 := rfl
    rw [c4, Int.add_mul, Int.mul_assoc 2 x y]
  rw [h4, Int.neg_add]
  have ha : x * x + y * y + 2 * x * y + (-(2 * x * y) + -(2 * x * y)) =
      x * x + y * y + -(2 * x * y) + (2 * x * y + -(2 * x * y)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem ricciSplitGap_nonneg (x y : Int) :
    0 <= ricciSplitGap x y := by
  rw [ricciSplitGap_factor]
  if h : 0 <= x - y then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (x - y) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (x - y) (x - y)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem ricciSplitGap_diag (x : Int) :
    ricciSplitGap x x = 0 := by
  rw [ricciSplitGap_factor, Int.sub_self, Int.mul_zero]

theorem ricciSplitGap_symm (x y : Int) :
    ricciSplitGap y x = ricciSplitGap x y := by
  rw [ricciSplitGap_factor, ricciSplitGap_factor]
  have hf : y - x = -(x - y) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.neg_mul_neg]

theorem chenA2_refl (n : Int) : chenA2 n n = 0 := by
  dsimp [chenA2]
  rw [Int.sub_self]

theorem chenA2_zero_n1 (n : Int) : chenA2 n 0 = n * (n - 1) := by
  dsimp [chenA2]
  rw [Int.sub_zero]

theorem chenA2_one_n1 (n : Int) : chenA2 n 1 = n * (n - 1) := by
  dsimp [chenA2]
  rw [Int.sub_zero]

theorem chenA2_nonneg (n n1 : Int) (hn1 : 1 <= n1) (hle : n1 <= n) :
    0 <= chenA2 n n1 := by
  dsimp [chenA2]
  have hn0 : 0 <= n := Int.le_trans (by decide : (0 : Int) <= 1) (Int.le_trans hn1 hle)
  have hm1 : 0 <= n1 - 1 := Int.sub_nonneg.mpr hn1
  have hm2 : n1 - 1 <= n - 1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_right hle (-1)
  have hmul := Int.mul_le_mul hle hm2 hm1 hn0
  exact Int.sub_nonneg.mpr hmul

theorem chenBNum_nonneg (n k s : Int) (hs : s <= n + k - 1) :
    0 <= chenBNum n k s := by
  dsimp [chenBNum]
  have hnn : 0 <= n * n := by
    if h : 0 <= n then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - n := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg n n]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.mul_nonneg hnn (Int.sub_nonneg.mpr hs)

theorem chenBNum_pos_when_s_lt (n k s : Int) (hn : 0 < n) (hs : s < n + k - 1) :
    0 < chenBNum n k s := by
  dsimp [chenBNum]
  exact Int.mul_pos (Int.mul_pos hn hn) (Int.sub_pos.mpr hs)

theorem wintgenGap18_symm12 (k1 k2 k3 : Int) :
    wintgenGap18 k2 k1 k3 = wintgenGap18 k1 k2 k3 := by
  dsimp [wintgenGap18]
  have hs : k2 + k1 + k3 = k1 + k2 + k3 := by rw [Int.add_comm k2 k1]
  have hp : k2 * k1 + k1 * k3 + k3 * k2 = k1 * k2 + k2 * k3 + k3 * k1 := by
    rw [Int.mul_comm k2 k1, Int.mul_comm k1 k3, Int.mul_comm k3 k2]
    ac_rfl
  rw [hs, hp]

theorem wintgenGap18_scale (c k1 k2 k3 : Int) :
    wintgenGap18 (c * k1) (c * k2) (c * k3) = (c * c) * wintgenGap18 k1 k2 k3 := by
  dsimp [wintgenGap18]
  have hm1 : c * k1 + c * k2 + c * k3 = c * (k1 + k2 + k3) := by
    rw [← Int.mul_add, ← Int.mul_add]
  have hm2 : c * k1 * (c * k2) + c * k2 * (c * k3) + c * k3 * (c * k1) =
      (c * c) * (k1 * k2 + k2 * k3 + k3 * k1) := by
    have p1 : c * k1 * (c * k2) = (c * c) * (k1 * k2) := by ac_rfl
    have p2 : c * k2 * (c * k3) = (c * c) * (k2 * k3) := by ac_rfl
    have p3 : c * k3 * (c * k1) = (c * c) * (k3 * k1) := by ac_rfl
    rw [p1, p2, p3, ← Int.mul_add, ← Int.mul_add]
  have hsq : c * (k1 + k2 + k3) * (c * (k1 + k2 + k3)) =
      (c * c) * ((k1 + k2 + k3) * (k1 + k2 + k3)) := by ac_rfl
  rw [hm1, hm2, hsq]
  have ha : 3 * (c * c * (k1 * k2 + k2 * k3 + k3 * k1)) =
      (c * c) * (3 * (k1 * k2 + k2 * k3 + k3 * k1)) := by ac_rfl
  rw [ha, Int.mul_sub]

theorem wintgenGap18_shift (d k1 k2 k3 : Int) :
    wintgenGap18 (k1 + d) (k2 + d) (k3 + d) = wintgenGap18 k1 k2 k3 := by
  have h1 : (k1 + d) - (k2 + d) = k1 - k2 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : k1 + d + (-k2 + -d) = k1 + -k2 + (d + -d) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  have h2 : (k2 + d) - (k3 + d) = k2 - k3 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : k2 + d + (-k3 + -d) = k2 + -k3 + (d + -d) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  have h3 : (k3 + d) - (k1 + d) = k3 - k1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : k3 + d + (-k1 + -d) = k3 + -k1 + (d + -d) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  have hdbl : 2 * wintgenGap18 (k1 + d) (k2 + d) (k3 + d) = 2 * wintgenGap18 k1 k2 k3 := by
    rw [wintgenGap18_double_eq_sos, h1, h2, h3, ← wintgenGap18_double_eq_sos]
  have hc : ∀ x y : Int, 2 * x = 2 * y -> x = y := fun x y h => by
    have c2 : ∀ a : Int, 2 * a = a + a := fun a => by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2, Int.add_mul, Int.one_mul]
    rw [c2 x, c2 y] at h
    match Int.lt_trichotomy x y with
    | Or.inl hlt => exact False.elim (Int.ne_of_lt (Int.add_lt_add hlt hlt) h)
    | Or.inr (Or.inl heq) => exact heq
    | Or.inr (Or.inr hgt) => exact False.elim (Int.ne_of_gt (Int.add_lt_add hgt hgt) h)
  exact hc _ _ hdbl

theorem chen_umbilic_gap_zero : wintgenGap18 2 2 2 = 0 := rfl

theorem ricci_dim3_ratio : (3 : Int) * 3 = 9 := rfl

end ChenStatSubmanifolds
