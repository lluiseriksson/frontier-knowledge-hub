/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10972
  Cai et al. — CoSR Stochastic Rounding Variance & Frechet-Hoeffding Covariance Bounds
  (20 theorems, Init-only).
-/

namespace CosrStochRoundFrechet

def min2 (a b : Int) : Int := if _h : a <= b then a else b

def max2 (a b : Int) : Int := if _h : a <= b then b else a

def srVar4 (u p : Int) : Int := 4 * (p * (u - p))

def srVarGap (u p : Int) : Int := u * u - srVar4 u p

def kappaPlusNum (u p q : Int) : Int := u * min2 p q - p * q

def kappaMinusNum (u p q : Int) : Int := u * max2 0 (p + q - u) - p * q

theorem sr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl a
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl b

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl b
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem srVar4_nonneg {u p : Int} (hp : 0 <= p) (hpu : p <= u) : 0 <= srVar4 u p :=
  Int.mul_nonneg (by decide) (Int.mul_nonneg hp (Int.sub_nonneg_of_le hpu))

theorem srVarGap_factored (u p : Int) : srVarGap u p = (u - 2 * p) * (u - 2 * p) := by
  unfold srVarGap srVar4
  rw [Int.mul_sub p u p, Int.mul_sub 4 (p * u) (p * p), Int.mul_comm p u]
  have hs : forall a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
    intro a b
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
    rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
  rw [hs u (2 * p)]
  have h1 : (2 * p) * (2 * p) = 4 * (p * p) := by
    rw [Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p), Int.mul_assoc 2 p p, <- Int.mul_assoc 2 2 (p * p)]
    rfl
  have h2 : 2 * (u * (2 * p)) = 4 * (u * p) := by
    rw [<- Int.mul_assoc u 2 p, Int.mul_comm u 2, Int.mul_assoc 2 u p, <- Int.mul_assoc 2 2 (u * p)]
    rfl
  rw [h1, h2]
  rw [@Int.sub_eq_add_neg (4 * (u * p)) (4 * (p * p)), @Int.sub_eq_add_neg (u * u) (4 * (u * p) + -(4 * (p * p)))]
  rw [@Int.neg_add (4 * (u * p)) (-(4 * (p * p))), Int.neg_neg]
  rw [Int.add_comm (-(4 * (u * p))) (4 * (p * p)), <- Int.add_assoc (u * u) (4 * (p * p)) (-(4 * (u * p)))]
  rw [<- @Int.sub_eq_add_neg (u * u + 4 * (p * p)) (4 * (u * p))]

theorem srVarGap_nonneg (u p : Int) : 0 <= srVarGap u p := by
  rw [srVarGap_factored]
  exact sr_sq_nonneg (u - 2 * p)

theorem srVar4_le_uSq (u p : Int) : srVar4 u p <= u * u :=
  Int.le_of_sub_nonneg (srVarGap_nonneg u p)

theorem srVarGap_half (h : Int) : srVarGap (2 * h) h = 0 := by
  rw [srVarGap_factored, Int.sub_self, Int.mul_zero]

theorem srVar4_zero (u : Int) : srVar4 u 0 = 0 := by
  unfold srVar4
  rw [Int.zero_mul, Int.mul_zero]

theorem srVar4_full (u : Int) : srVar4 u u = 0 := by
  unfold srVar4
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem kappaPlusNum_nonneg {u p q : Int}
    (hp0 : 0 <= p) (hpu : p <= u) (hq0 : 0 <= q) (hqu : q <= u) :
    0 <= kappaPlusNum u p q := by
  unfold kappaPlusNum min2
  match (inferInstance : Decidable (p <= q)) with
  | isTrue hpq =>
    rw [dite_eq_left hpq]
    have hf : u * p - p * q = p * (u - q) := by
      rw [Int.mul_comm u p, <- Int.mul_sub p u q]
    rw [hf]
    exact Int.mul_nonneg hp0 (Int.sub_nonneg_of_le hqu)
  | isFalse hpq =>
    rw [dite_eq_right hpq]
    have hf : u * q - p * q = (u - p) * q := (Int.sub_mul u p q).symm
    rw [hf]
    exact Int.mul_nonneg (Int.sub_nonneg_of_le hpu) hq0

theorem kappaMinusNum_nonpos {u p q : Int}
    (hp0 : 0 <= p) (hpu : p <= u) (hq0 : 0 <= q) (hqu : q <= u) :
    kappaMinusNum u p q <= 0 := by
  unfold kappaMinusNum max2
  match (inferInstance : Decidable (0 <= p + q - u)) with
  | isTrue h =>
    rw [dite_eq_left h]
    have hf : u * (p + q - u) - p * q = -((u - p) * (u - q)) := by
      rw [Int.mul_sub u (p + q) u, Int.mul_add u p q]
      rw [Int.sub_mul u p (u - q), Int.mul_sub u u q, Int.mul_sub p u q, Int.mul_comm p u]
      have hneg : -(u * u - u * q - (u * p - p * q)) = u * p + u * q - u * u - p * q := by
        rw [@Int.sub_eq_add_neg (u * u) (u * q), @Int.sub_eq_add_neg (u * p) (p * q)]
        rw [@Int.sub_eq_add_neg (u * u + -(u * q)) (u * p + -(p * q)), @Int.neg_add (u * p) (-(p * q)), Int.neg_neg]
        rw [@Int.neg_add (u * u + -(u * q)) (-(u * p) + p * q), @Int.neg_add (u * u) (-(u * q)), Int.neg_neg]
        rw [@Int.neg_add (-(u * p)) (p * q), Int.neg_neg]
        rw [@Int.sub_eq_add_neg (u * p + u * q) (u * u), @Int.sub_eq_add_neg ((u * p + u * q) + -(u * u)) (p * q)]
        rw [Int.add_comm (-(u * u)) (u * q)]
        rw [<- Int.add_assoc (u * q + -(u * u)) (u * p) (-(p * q))]
        rw [Int.add_comm (u * q + -(u * u)) (u * p), <- Int.add_assoc (u * p) (u * q) (-(u * u))]
      exact hneg.symm
    rw [hf]
    exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le hpu) (Int.sub_nonneg_of_le hqu))
  | isFalse h =>
    rw [dite_eq_right h, Int.mul_zero, Int.zero_sub]
    exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg hp0 hq0)

theorem kappa_interval_nonneg {u p q : Int}
    (hp0 : 0 <= p) (hpu : p <= u) (hq0 : 0 <= q) (hqu : q <= u) :
    kappaMinusNum u p q <= kappaPlusNum u p q :=
  Int.le_trans (kappaMinusNum_nonpos hp0 hpu hq0 hqu) (kappaPlusNum_nonneg hp0 hpu hq0 hqu)

theorem kappaPlusNum_comm (u p q : Int) : kappaPlusNum u q p = kappaPlusNum u p q := by
  unfold kappaPlusNum min2
  rw [Int.mul_comm q p]
  match (inferInstance : Decidable (q <= p)), (inferInstance : Decidable (p <= q)) with
  | isTrue hqp, isTrue hpq =>
    rw [dite_eq_left hqp, dite_eq_left hpq, Int.le_antisymm hqp hpq]
  | isTrue hqp, isFalse hnpq => rw [dite_eq_left hqp, dite_eq_right hnpq]
  | isFalse hnqp, isTrue hpq => rw [dite_eq_right hnqp, dite_eq_left hpq]
  | isFalse hnqp, isFalse hnpq =>
    exact False.elim (match Int.le_total p q with | Or.inl h => hnpq h | Or.inr h => hnqp h)

theorem kappaMinusNum_comm (u p q : Int) : kappaMinusNum u q p = kappaMinusNum u p q := by
  unfold kappaMinusNum
  rw [Int.add_comm q p, Int.mul_comm q p]

theorem kappaPlusNum_zero_left (u q : Int) (hq : 0 <= q) : kappaPlusNum u 0 q = 0 := by
  unfold kappaPlusNum min2
  rw [dite_eq_left hq, Int.mul_zero, Int.zero_mul, Int.sub_self]

theorem kappaMinusNum_zero_left {u q : Int} (hq : q <= u) : kappaMinusNum u 0 q = 0 := by
  unfold kappaMinusNum max2
  rw [Int.zero_add, Int.zero_mul, Int.sub_zero]
  match (inferInstance : Decidable (0 <= q - u)) with
  | isTrue h =>
    have heq : q - u = 0 := Int.le_antisymm (Int.sub_nonpos_of_le hq) h
    rw [dite_eq_left h, heq, Int.mul_zero]
  | isFalse h => rw [dite_eq_right h, Int.mul_zero]

theorem kappaPlusNum_diag (u p : Int) : kappaPlusNum u p p = p * (u - p) := by
  unfold kappaPlusNum min2
  rw [dite_eq_left (Int.le_refl p), Int.mul_comm u p, <- Int.mul_sub p u p]

end CosrStochRoundFrechet
