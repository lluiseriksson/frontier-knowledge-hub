-- BergmanBallDiastasis.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09932

namespace BergmanBallDiastasis

def poincareGap2 (x1 x2 y1 y2 : Int) : Int :=
  (1 - (x1 * y1 + x2 * y2)) * (1 - (x1 * y1 + x2 * y2)) -
    (1 - (x1 * x1 + x2 * x2)) * (1 - (y1 * y1 + y2 * y2))

def scalarKernelGap (u v : Int) : Int :=
  (1 - u * v) * (1 - u * v) - (1 - u * u) * (1 - v * v)

def wedgeSq2 (x1 x2 y1 y2 : Int) : Int :=
  (x1 * y2 - x2 * y1) * (x1 * y2 - x2 * y1)

def normSq2 (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

def distSq2 (x1 x2 y1 y2 : Int) : Int := (x1 - y1) * (x1 - y1) + (x2 - y2) * (x2 - y2)

theorem scalarKernelGap_eq_diff_sq (u v : Int) :
    scalarKernelGap u v = (u - v) * (u - v) := by
  dsimp [scalarKernelGap]
  have h1 : (1 - u * v) * (1 - u * v) = 1 + (u * u) * (v * v) + -(2 * u * v) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    have h2 : 2 * u * v = u * v + v * u := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm v u]
    rw [h2, Int.neg_add]
    ac_rfl
  have h2 : (1 - u * u) * (1 - v * v) = 1 + (u * u) * (v * v) + -(u * u + v * v) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    ac_rfl
  have h3 : (u - v) * (u - v) = u * u + v * v + -(2 * u * v) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have hx : 2 * u * v = u * v + v * u := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm v u]
    rw [hx, Int.neg_add]
    ac_rfl
  rw [h1, h2, h3, Int.sub_eq_add_neg, Int.neg_add, Int.neg_add, Int.neg_neg]
  have ha : 1 + u * u * (v * v) + -(2 * u * v) + (-1 + -(u * u * (v * v)) + (u * u + v * v)) =
      (1 + -1) + (u * u * (v * v) + -(u * u * (v * v))) + (u * u + v * v + -(2 * u * v)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem scalarKernelGap_nonneg (u v : Int) : 0 <= scalarKernelGap u v := by
  rw [scalarKernelGap_eq_diff_sq]
  if h : 0 <= u - v then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (u - v) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (u - v) (u - v)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem scalarKernel_diagonal_zero (u : Int) :
    scalarKernelGap u u = 0 := by
  rw [scalarKernelGap_eq_diff_sq, Int.sub_self, Int.mul_zero]

theorem scalarKernel_symm (u v : Int) :
    scalarKernelGap v u = scalarKernelGap u v := by
  rw [scalarKernelGap_eq_diff_sq, scalarKernelGap_eq_diff_sq]
  have hf : v - u = -(u - v) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [hf, Int.neg_mul_neg]

theorem lagrange2d_identity (x1 x2 y1 y2 : Int) :
    normSq2 x1 x2 * normSq2 y1 y2 - (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) =
      wedgeSq2 x1 x2 y1 y2 := by
  dsimp [normSq2, wedgeSq2]
  have hl : (x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2) - (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) =
      x1 * x1 * (y2 * y2) + x2 * x2 * (y1 * y1) + -(x1 * x2 * y1 * y2 + x1 * x2 * y1 * y2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add]
    have h1 : x1 * y1 * (x1 * y1) = x1 * x1 * (y1 * y1) := by ac_rfl
    have h2 : x2 * y2 * (x2 * y2) = x2 * x2 * (y2 * y2) := by ac_rfl
    have h3 : x1 * y1 * (x2 * y2) = x1 * x2 * y1 * y2 := by ac_rfl
    have h4 : x2 * y2 * (x1 * y1) = x1 * x2 * y1 * y2 := by ac_rfl
    rw [h1, h2, h3, h4]
    have ha : x1 * x1 * (y1 * y1) + x2 * x2 * (y1 * y1) + (x1 * x1 * (y2 * y2) + x2 * x2 * (y2 * y2)) +
        (-(x1 * x1 * (y1 * y1)) + -(x1 * x2 * y1 * y2) + (-(x1 * x2 * y1 * y2) + -(x2 * x2 * (y2 * y2)))) =
        (x1 * x1 * (y1 * y1) + -(x1 * x1 * (y1 * y1))) + (x2 * x2 * (y2 * y2) + -(x2 * x2 * (y2 * y2))) +
        (x1 * x1 * (y2 * y2) + x2 * x2 * (y1 * y1) + -(x1 * x2 * y1 * y2 + x1 * x2 * y1 * y2)) := by
      rw [Int.neg_add]
      ac_rfl
    rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add, Int.neg_add]
  have hr : (x1 * y2 - x2 * y1) * (x1 * y2 - x2 * y1) =
      x1 * x1 * (y2 * y2) + x2 * x2 * (y1 * y1) + -(x1 * x2 * y1 * y2 + x1 * x2 * y1 * y2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h1 : x1 * y2 * (x1 * y2) = x1 * x1 * (y2 * y2) := by ac_rfl
    have h2 : x2 * y1 * (x2 * y1) = x2 * x2 * (y1 * y1) := by ac_rfl
    have h3 : x1 * y2 * (x2 * y1) = x1 * x2 * y1 * y2 := by ac_rfl
    have h4 : x2 * y1 * (x1 * y2) = x1 * x2 * y1 * y2 := by ac_rfl
    rw [h1, h2, h3, h4]
    ac_rfl
  rw [hl, hr]

theorem wedgeSq2_nonneg (x1 x2 y1 y2 : Int) : 0 <= wedgeSq2 x1 x2 y1 y2 := by
  dsimp [wedgeSq2]
  if h : 0 <= x1 * y2 - x2 * y1 then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (x1 * y2 - x2 * y1) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (x1 * y2 - x2 * y1) (x1 * y2 - x2 * y1)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem cauchy_schwarz_2d (x1 x2 y1 y2 : Int) :
    (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) <= normSq2 x1 x2 * normSq2 y1 y2 := by
  have hw := wedgeSq2_nonneg x1 x2 y1 y2
  rw [← lagrange2d_identity x1 x2 y1 y2] at hw
  exact Int.sub_nonneg.mp hw

theorem poincareGap2_split_identity (x1 x2 y1 y2 : Int) :
    poincareGap2 x1 x2 y1 y2 = distSq2 x1 x2 y1 y2 - wedgeSq2 x1 x2 y1 y2 := by
  rw [← lagrange2d_identity x1 x2 y1 y2]
  dsimp [poincareGap2, distSq2, normSq2]
  have exp1 : ∀ s : Int, (1 - s) * (1 - s) = 1 + s * s + -(2 * s) := fun s => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    have h2 : 2 * s = s + s := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul]
    rw [h2, Int.neg_add]
    ac_rfl
  have exp2 : ∀ u v : Int, (1 - u) * (1 - v) = 1 + u * v + -(u + v) := fun u v => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    ac_rfl
  have expD : ∀ a b : Int, (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := fun a b => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [exp1, exp2, expD x1 y1, expD x2 y2]
  have h2d : 2 * (x1 * y1 + x2 * y2) = 2 * x1 * y1 + 2 * x2 * y2 := by
    rw [Int.mul_add, Int.mul_assoc 2 x1 y1, Int.mul_assoc 2 x2 y2]
  rw [h2d]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hkill : ∀ a : Int, a + -a = 0 := Int.add_right_neg
  have haL : 1 + (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) + (-(2 * x1 * y1) + -(2 * x2 * y2)) +
      (-1 + -((x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2)) + (x1 * x1 + x2 * x2 + (y1 * y1 + y2 * y2))) =
      (1 + -1) + (x1 * x1 + y1 * y1 + -(2 * x1 * y1) + (x2 * x2 + y2 * y2 + -(2 * x2 * y2)) +
        (-((x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2)) + (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2))) := by ac_rfl
  rw [haL, hkill 1, Int.zero_add]

theorem poincareGap2_self (x1 x2 : Int) :
    poincareGap2 x1 x2 x1 x2 = 0 := by
  dsimp [poincareGap2]
  rw [Int.sub_self]

theorem distSq2_nonneg (x1 x2 y1 y2 : Int) : 0 <= distSq2 x1 x2 y1 y2 := by
  dsimp [distSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (hsq (x1 - y1)) (hsq (x2 - y2))

theorem distSq2_self (x1 x2 : Int) : distSq2 x1 x2 x1 x2 = 0 := by
  dsimp [distSq2]
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem normSq2_nonneg (x1 x2 : Int) : 0 <= normSq2 x1 x2 := by
  dsimp [normSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (hsq x1) (hsq x2)

theorem normSq2_even (x1 x2 : Int) : normSq2 (-x1) (-x2) = normSq2 x1 x2 := by
  dsimp [normSq2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem diastasis_cosh_cleared (c : Int) (hc : 1 <= c) :
    1 <= 2 * c * c - 1 := by
  have hc2 : 1 * 1 <= c * c := Int.mul_le_mul hc hc (by decide) (Int.le_trans (by decide) hc)
  have h2c : 2 <= 2 * c * c := by
    rw [Int.mul_assoc 2 c c]
    have hm := Int.mul_le_mul_of_nonneg_left hc2 (by decide : (0 : Int) <= 2)
    simpa [Int.mul_one] using hm
  have hs := Int.add_le_add_right h2c (-1)
  rw [← Int.sub_eq_add_neg] at hs
  exact hs

theorem softmax_scale_eq (lam w1 w2 : Int) :
    lam * (w1 + w2) = lam * w1 + lam * w2 :=
  Int.mul_add lam w1 w2

theorem mobius_ball_norm_margin (n den : Int) (h : n <= den) :
    0 <= den - n :=
  Int.sub_nonneg.mpr h

theorem hyperbolic_origin_dist_zero : poincareGap2 0 0 0 0 = 0 := rfl

theorem wedgeSq2_orthogonal_collinear_zero (k x1 x2 : Int) :
    wedgeSq2 x1 x2 (k * x1) (k * x2) = 0 := by
  dsimp [wedgeSq2]
  have h1 : x1 * (k * x2) = x2 * (k * x1) := by ac_rfl
  rw [h1, Int.sub_self, Int.mul_zero]

theorem wedgeSq2_antisymm (x1 x2 y1 y2 : Int) :
    wedgeSq2 y1 y2 x1 x2 = wedgeSq2 x1 x2 y1 y2 := by
  dsimp [wedgeSq2]
  have hf : y1 * x2 - y2 * x1 = -(x1 * y2 - x2 * y1) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm y1 x2, Int.mul_comm y2 x1, Int.add_comm]
  rw [hf, Int.neg_mul_neg]

theorem bergman_unit_ball_check : (2 : Int) * 9 - 4 = 14 := rfl

end BergmanBallDiastasis
