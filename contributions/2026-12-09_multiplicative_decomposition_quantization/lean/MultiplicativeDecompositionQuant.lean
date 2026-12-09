-- MultiplicativeDecompositionQuant.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10076

namespace MultiplicativeDecompositionQuant

structure Bidegree where
  k : Int
  d : Int

def cupDeg (x y : Bidegree) : Bidegree := ⟨x.k + y.k, x.d + y.d⟩

def unitDeg : Bidegree := ⟨0, 0⟩

def truncShift (i dimB : Int) : Int := i + dimB

def dualPerversity (r k : Int) : Int := 2 * r - k

theorem cupDeg_assoc (x y z : Bidegree) :
    cupDeg (cupDeg x y) z = cupDeg x (cupDeg y z) := by
  cases x; cases y; cases z
  dsimp [cupDeg]
  simp [Int.add_assoc]

theorem cupDeg_comm (x y : Bidegree) :
    cupDeg x y = cupDeg y x := by
  cases x; cases y
  dsimp [cupDeg]
  simp [Int.add_comm]

theorem cupDeg_unit_left (x : Bidegree) :
    cupDeg unitDeg x = x := by
  cases x
  dsimp [cupDeg, unitDeg]
  simp

theorem cupDeg_unit_right (x : Bidegree) :
    cupDeg x unitDeg = x := by
  cases x
  dsimp [cupDeg, unitDeg]
  simp

theorem perverse_filtration_mul (k1 k2 i j : Int) (h1 : k1 <= i) (h2 : k2 <= j) :
    k1 + k2 <= i + j :=
  Int.add_le_add h1 h2

theorem perverse_filtration_monotone (k i1 i2 : Int) (hk : k <= i1) (hi : i1 <= i2) :
    k <= i2 :=
  Int.le_trans hk hi

theorem bigraded_diagonal_preserved (x y : Bidegree) (hx : x.k <= x.d) (hy : y.k <= y.d) :
    (cupDeg x y).k <= (cupDeg x y).d := by
  dsimp [cupDeg]
  exact Int.add_le_add hx hy

theorem truncShift_mul_formula (i j dimB : Int) :
    truncShift i dimB + truncShift j dimB - dimB = truncShift (i + j) dimB := by
  dsimp [truncShift]
  simp [Int.sub_eq_add_neg, Int.add_assoc, Int.add_comm, Int.add_left_comm, Int.add_right_neg]

theorem truncShift_monotone (i1 i2 dimB : Int) (hi : i1 <= i2) :
    truncShift i1 dimB <= truncShift i2 dimB := by
  dsimp [truncShift]
  exact Int.add_le_add_right hi dimB

theorem truncShift_base_zero (i : Int) : truncShift i 0 = i := by
  dsimp [truncShift]
  exact Int.add_zero i

theorem truncShift_superadditive_shift (i j dimB : Int) (hi : 0 <= i) (hj : 0 <= j) :
    truncShift i dimB <= truncShift (i + j) dimB ∧
      truncShift j dimB <= truncShift (i + j) dimB := by
  dsimp [truncShift]
  constructor
  · have hs := Int.add_le_add_left hj i
    rw [Int.add_zero] at hs
    exact Int.add_le_add_right hs dimB
  · have hs := Int.add_le_add_right hi j
    rw [Int.zero_add] at hs
    exact Int.add_le_add_right hs dimB

theorem dualPerversity_involution (r k : Int) :
    dualPerversity r (dualPerversity r k) = k := by
  dsimp [dualPerversity]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 2 * r + (-(2 * r) + k) = (2 * r + -(2 * r)) + k := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem dualPerversity_sum (r k : Int) :
    k + dualPerversity r k = 2 * r := by
  dsimp [dualPerversity]
  rw [Int.sub_eq_add_neg]
  have ha : k + (2 * r + -k) = (k + -k) + 2 * r := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem dualPerversity_fixed_center (r : Int) :
    dualPerversity r r = r := by
  dsimp [dualPerversity]
  have h2 : (2 : Int) * r = r + r := by
    have h21 : (2 : Int) = 1 + 1 := rfl
    rw [h21, Int.add_mul, Int.one_mul]
  rw [h2, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem dualPerversity_reverses (r k1 k2 : Int) (h : k1 <= k2) :
    dualPerversity r k2 <= dualPerversity r k1 := by
  dsimp [dualPerversity]
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (2 * r)

theorem dualPerversity_nonneg_of_le (r k : Int) (hk : k <= 2 * r) :
    0 <= dualPerversity r k := by
  dsimp [dualPerversity]
  exact Int.sub_nonneg.mpr hk

theorem graded_product_nonneg (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 * m2 :=
  Int.mul_nonneg h1 h2

theorem perverse_truncation_upper_cap (i j dimB : Int) (hi : i <= 2 * dimB) (hj : j <= 2 * dimB) :
    i + j <= 4 * dimB := by
  have h := Int.add_le_add hi hj
  have hc : 2 * dimB + 2 * dimB = 4 * dimB := by
    rw [← Int.add_mul]
    rfl
  rw [hc] at h
  exact h

theorem poincare_total_degree_cap (d1 d2 maxD : Int) (h1 : d1 <= maxD) (h2 : d2 <= maxD) :
    d1 + d2 <= 2 * maxD := by
  have h := Int.add_le_add h1 h2
  have hc : maxD + maxD = 2 * maxD := by
    have h21 : (2 : Int) = 1 + 1 := rfl
    rw [h21, Int.add_mul, Int.one_mul]
  rw [hc] at h
  exact h

theorem perverse_step_lift (i dimB : Int) :
    truncShift (i + 1) dimB = truncShift i dimB + 1 := by
  dsimp [truncShift]
  ac_rfl

end MultiplicativeDecompositionQuant
