/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11102
  Carlos Alberto Alcalde — Symplectic Kahler Compatibility & Lagrange Identity
  (20 theorems, Init-only).
-/

namespace OrderingPolarizationPriors

def sympForm2 (u1 u2 v1 v2 : Int) : Int := u1 * v2 - u2 * v1

def metricJ (u1 u2 v1 v2 : Int) : Int := u1 * v1 + u2 * v2

def normSq2 (u1 u2 : Int) : Int := u1 * u1 + u2 * u2

theorem kah_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem sympForm2_diag (u1 u2 : Int) : sympForm2 u1 u2 u1 u2 = 0 := by
  unfold sympForm2
  rw [Int.mul_comm u2 u1]
  exact Int.sub_self (u1 * u2)

theorem sympForm2_antisymm (u1 u2 v1 v2 : Int) :
    sympForm2 v1 v2 u1 u2 = -(sympForm2 u1 u2 v1 v2) := by
  unfold sympForm2
  rw [Int.mul_comm v1 u2, Int.mul_comm v2 u1, @Int.neg_sub (u1 * v2) (u2 * v1)]

theorem metricJ_symm (u1 u2 v1 v2 : Int) : metricJ v1 v2 u1 u2 = metricJ u1 u2 v1 v2 := by
  unfold metricJ
  rw [Int.mul_comm v1 u1, Int.mul_comm v2 u2]

theorem metricJ_diag (u1 u2 : Int) : metricJ u1 u2 u1 u2 = normSq2 u1 u2 := rfl

theorem sympForm2_J_invar (u1 u2 v1 v2 : Int) :
    sympForm2 (-u2) u1 (-v2) v1 = sympForm2 u1 u2 v1 v2 := by
  unfold sympForm2
  rw [Int.neg_mul u2 v1, Int.mul_neg u1 v2, @Int.sub_eq_add_neg (-(u2 * v1)) (-(u1 * v2)), Int.neg_neg]
  rw [Int.add_comm (-(u2 * v1)) (u1 * v2), <- @Int.sub_eq_add_neg (u1 * v2) (u2 * v1)]

theorem metricJ_J_invar (u1 u2 v1 v2 : Int) :
    metricJ (-u2) u1 (-v2) v1 = metricJ u1 u2 v1 v2 := by
  unfold metricJ
  rw [Int.neg_mul_neg u2 v2, Int.add_comm (u2 * v2) (u1 * v1)]

theorem metricJ_orth_J (u1 u2 : Int) : metricJ u1 u2 (-u2) u1 = 0 := by
  unfold metricJ
  rw [Int.mul_neg u1 u2, Int.mul_comm u2 u1, Int.add_left_neg]

theorem sympForm2_orth_self_J (u1 u2 : Int) : sympForm2 u1 u2 (-u2) u1 = normSq2 u1 u2 := by
  unfold sympForm2 normSq2
  rw [Int.mul_neg u2 u2, @Int.sub_eq_add_neg (u1 * u1) (-(u2 * u2)), Int.neg_neg]

theorem kah_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem kah_sqAdd_expand (a b : Int) : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem lagrange_kahler (u1 u2 v1 v2 : Int) :
    sympForm2 u1 u2 v1 v2 * sympForm2 u1 u2 v1 v2 + metricJ u1 u2 v1 v2 * metricJ u1 u2 v1 v2 =
      normSq2 u1 u2 * normSq2 v1 v2 := by
  unfold sympForm2 metricJ normSq2
  have hc : (u1 * v2) * (u2 * v1) = (u1 * v1) * (u2 * v2) := by
    have hL : (u1 * v2) * (u2 * v1) = u1 * (u2 * (v1 * v2)) := by
      rw [Int.mul_assoc u1 v2 (u2 * v1), Int.mul_comm v2 (u2 * v1), Int.mul_assoc u2 v1 v2]
    have hR : (u1 * v1) * (u2 * v2) = u1 * (u2 * (v1 * v2)) := by
      rw [Int.mul_assoc u1 v1 (u2 * v2), Int.mul_comm v1 (u2 * v2), Int.mul_assoc u2 v2 v1, Int.mul_comm v2 v1]
    rw [hL, hR]
  rw [kah_sqSub_expand (u1 * v2) (u2 * v1), kah_sqAdd_expand (u1 * v1) (u2 * v2), hc]
  rw [@Int.sub_eq_add_neg ((u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1)) (2 * ((u1 * v1) * (u2 * v2)))]
  rw [Int.add_comm ((u1 * v1) * (u1 * v1) + (u2 * v2) * (u2 * v2)) (2 * ((u1 * v1) * (u2 * v2)))]
  rw [Int.add_assoc ((u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1)) (-(2 * ((u1 * v1) * (u2 * v2)))) _]
  rw [<- Int.add_assoc (-(2 * ((u1 * v1) * (u2 * v2)))) (2 * ((u1 * v1) * (u2 * v2))) _, Int.add_left_neg, Int.zero_add]
  have hsq : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  rw [hsq u1 v2, hsq u2 v1, hsq u1 v1, hsq u2 v2]
  rw [Int.add_assoc ((u1 * u1) * (v2 * v2)) ((u2 * u2) * (v1 * v1)) ((u1 * u1) * (v1 * v1) + (u2 * u2) * (v2 * v2))]
  rw [Int.add_comm ((u2 * u2) * (v1 * v1)) ((u1 * u1) * (v1 * v1) + (u2 * u2) * (v2 * v2))]
  rw [Int.add_assoc ((u1 * u1) * (v1 * v1)) ((u2 * u2) * (v2 * v2)) ((u2 * u2) * (v1 * v1))]
  rw [Int.add_comm ((u2 * u2) * (v2 * v2)) ((u2 * u2) * (v1 * v1))]
  rw [<- Int.add_assoc ((u1 * u1) * (v2 * v2)) ((u1 * u1) * (v1 * v1)) ((u2 * u2) * (v1 * v1) + (u2 * u2) * (v2 * v2))]
  rw [Int.add_comm ((u1 * u1) * (v2 * v2)) ((u1 * u1) * (v1 * v1))]
  rw [<- Int.mul_add (u1 * u1) (v1 * v1) (v2 * v2), <- Int.mul_add (u2 * u2) (v1 * v1) (v2 * v2)]
  rw [<- Int.add_mul (u1 * u1) (u2 * u2) (v1 * v1 + v2 * v2)]

theorem cauchy_schwarz_metricJ (u1 u2 v1 v2 : Int) :
    metricJ u1 u2 v1 v2 * metricJ u1 u2 v1 v2 <= normSq2 u1 u2 * normSq2 v1 v2 := by
  rw [<- lagrange_kahler u1 u2 v1 v2]
  have h := Int.add_le_add_right (kah_sq_nonneg (sympForm2 u1 u2 v1 v2)) (metricJ u1 u2 v1 v2 * metricJ u1 u2 v1 v2)
  rw [Int.zero_add] at h
  exact h

theorem symp_sq_le_norm (u1 u2 v1 v2 : Int) :
    sympForm2 u1 u2 v1 v2 * sympForm2 u1 u2 v1 v2 <= normSq2 u1 u2 * normSq2 v1 v2 := by
  rw [<- lagrange_kahler u1 u2 v1 v2]
  have h := Int.add_le_add_left (kah_sq_nonneg (metricJ u1 u2 v1 v2)) (sympForm2 u1 u2 v1 v2 * sympForm2 u1 u2 v1 v2)
  rw [Int.add_zero] at h
  exact h

theorem normSq2_nonneg (u1 u2 : Int) : 0 <= normSq2 u1 u2 :=
  Int.add_nonneg (kah_sq_nonneg u1) (kah_sq_nonneg u2)

theorem normSq2_scale (k u1 u2 : Int) : normSq2 (k * u1) (k * u2) = k * k * normSq2 u1 u2 := by
  unfold normSq2
  have hk : forall z : Int, (k * z) * (k * z) = k * k * (z * z) := by
    intro z
    rw [Int.mul_assoc k z (k * z), Int.mul_comm z (k * z), Int.mul_assoc k z z, <- Int.mul_assoc k k (z * z)]
  rw [hk u1, hk u2, <- Int.mul_add (k * k) (u1 * u1) (u2 * u2)]

theorem sympForm2_scale_left (k u1 u2 v1 v2 : Int) :
    sympForm2 (k * u1) (k * u2) v1 v2 = k * sympForm2 u1 u2 v1 v2 := by
  unfold sympForm2
  rw [Int.mul_assoc k u1 v2, Int.mul_assoc k u2 v1, <- Int.mul_sub k (u1 * v2) (u2 * v1)]

theorem metricJ_scale_left (k u1 u2 v1 v2 : Int) :
    metricJ (k * u1) (k * u2) v1 v2 = k * metricJ u1 u2 v1 v2 := by
  unfold metricJ
  rw [Int.mul_assoc k u1 v1, Int.mul_assoc k u2 v2, <- Int.mul_add k (u1 * v1) (u2 * v2)]

theorem sympForm2_J_skew (u1 u2 v1 v2 : Int) :
    sympForm2 u1 u2 (-v2) v1 = metricJ u1 u2 v1 v2 := by
  unfold sympForm2 metricJ
  rw [Int.mul_neg u2 v2, @Int.sub_eq_add_neg (u1 * v1) (-(u2 * v2)), Int.neg_neg]

theorem normSq2_even (u1 u2 : Int) : normSq2 (-u1) (-u2) = normSq2 u1 u2 := by
  unfold normSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

end OrderingPolarizationPriors
