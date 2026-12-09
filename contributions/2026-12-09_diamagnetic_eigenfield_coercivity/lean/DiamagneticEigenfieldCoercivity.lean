/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11044
  Faghihifar & Berger — Diamagnetic Eigenfield Quadratic Coercivity & Schur Identity
  (20 theorems, Init-only).
-/

namespace DiamagneticEigenfieldCoercivity

def quadForm (a b d x y : Int) : Int := a * (x * x) + 2 * (b * (x * y)) + d * (y * y)

def minorDet (a b d : Int) : Int := a * d - b * b

theorem dia_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem quadForm_schur (a b d x y : Int) :
    a * quadForm a b d x y = (a * x + b * y) * (a * x + b * y) + minorDet a b d * (y * y) := by
  unfold quadForm minorDet
  rw [Int.mul_add a (a * (x * x) + 2 * (b * (x * y))) (d * (y * y))]
  rw [Int.mul_add a (a * (x * x)) (2 * (b * (x * y)))]
  rw [Int.add_mul (a * x) (b * y) (a * x + b * y), Int.mul_add (a * x) (a * x) (b * y), Int.mul_add (b * y) (a * x) (b * y)]
  rw [Int.mul_comm (b * y) (a * x), Int.sub_mul (a * d) (b * b) (y * y)]
  have hax : (a * x) * (a * x) = a * (a * (x * x)) := by
    rw [Int.mul_assoc a x (a * x), Int.mul_comm x (a * x), Int.mul_assoc a x x]
  have hby : (b * y) * (b * y) = (b * b) * (y * y) := by
    rw [Int.mul_assoc b y (b * y), Int.mul_comm y (b * y), Int.mul_assoc b y y, <- Int.mul_assoc b b (y * y)]
  have hxy : (a * x) * (b * y) + (a * x) * (b * y) = a * (2 * (b * (x * y))) := by
    have h1 : (a * x) * (b * y) = a * (b * (x * y)) := by
      rw [Int.mul_assoc a x (b * y), Int.mul_comm x (b * y), Int.mul_assoc b y x, Int.mul_comm y x]
    rw [h1, <- Int.two_mul (a * (b * (x * y))), <- Int.mul_assoc 2 a (b * (x * y))]
    rw [Int.mul_comm 2 a, Int.mul_assoc a 2 (b * (x * y))]
  have hady : a * (d * (y * y)) = (a * d) * (y * y) := (Int.mul_assoc a d (y * y)).symm
  rw [hax, hby, hady]
  rw [Int.add_assoc (a * (a * (x * x))) ((a * x) * (b * y)) (((a * x) * (b * y)) + (b * b) * (y * y))]
  rw [<- Int.add_assoc ((a * x) * (b * y)) ((a * x) * (b * y)) ((b * b) * (y * y)), hxy]
  rw [Int.add_assoc (a * (a * (x * x))) (a * (2 * (b * (x * y))) + (b * b) * (y * y)) ((a * d) * (y * y) - (b * b) * (y * y))]
  rw [Int.add_assoc (a * (2 * (b * (x * y)))) ((b * b) * (y * y)) ((a * d) * (y * y) - (b * b) * (y * y))]
  rw [@Int.sub_eq_add_neg ((a * d) * (y * y)) ((b * b) * (y * y))]
  rw [Int.add_comm ((a * d) * (y * y)) (-((b * b) * (y * y))), <- Int.add_assoc ((b * b) * (y * y)) (-((b * b) * (y * y))) ((a * d) * (y * y))]
  rw [Int.add_right_neg, Int.zero_add, <- Int.add_assoc (a * (a * (x * x))) (a * (2 * (b * (x * y)))) ((a * d) * (y * y))]

theorem quadForm_scaled_nonneg {a b d x y : Int} (hm : 0 <= minorDet a b d) :
    0 <= a * quadForm a b d x y := by
  rw [quadForm_schur]
  exact Int.add_nonneg (dia_sq_nonneg (a * x + b * y)) (Int.mul_nonneg hm (dia_sq_nonneg y))

theorem quadForm_nonneg {a b d x y : Int} (ha : 0 < a) (hm : 0 <= minorDet a b d) :
    0 <= quadForm a b d x y := by
  have hs := quadForm_scaled_nonneg (x := x) (y := y) hm
  match Int.le_total 0 (quadForm a b d x y) with
  | Or.inl h => exact h
  | Or.inr h =>
    have hn : 0 <= -(a * quadForm a b d x y) := by
      rw [<- Int.mul_neg a (quadForm a b d x y)]
      exact Int.mul_nonneg (Int.le_of_lt ha) (Int.neg_nonneg_of_nonpos h)
    have h0 : a * quadForm a b d x y = 0 := by
      have hle := Int.neg_le_neg hn
      rw [Int.neg_zero, Int.neg_neg] at hle
      exact Int.le_antisymm hle hs
    have hor := Int.mul_eq_zero.mp h0
    match hor with
    | Or.inl ha0 => exact absurd ha0 (Int.ne_of_gt ha)
    | Or.inr hq0 => rw [hq0]; exact Int.le_refl 0

theorem quadForm_zero (a b d : Int) : quadForm a b d 0 0 = 0 := by
  unfold quadForm
  rw [Int.mul_zero 0, Int.mul_zero a, Int.mul_zero b, Int.mul_zero 2, Int.mul_zero d, Int.add_zero, Int.add_zero]

theorem quadForm_neg (a b d x y : Int) : quadForm a b d (-x) (-y) = quadForm a b d x y := by
  unfold quadForm
  rw [Int.neg_mul_neg x x, Int.neg_mul_neg x y, Int.neg_mul_neg y y]

theorem quadForm_axis_x (a b d x : Int) : quadForm a b d x 0 = a * (x * x) := by
  unfold quadForm
  rw [Int.mul_zero x, Int.mul_zero b, Int.mul_zero 2, Int.add_zero, Int.mul_zero 0, Int.mul_zero d, Int.add_zero]

theorem quadForm_axis_y (a b d y : Int) : quadForm a b d 0 y = d * (y * y) := by
  unfold quadForm
  rw [Int.mul_zero 0, Int.mul_zero a, Int.zero_mul y, Int.mul_zero b, Int.mul_zero 2, Int.add_zero, Int.zero_add]

theorem quadForm_diag (a d x y : Int) : quadForm a 0 d x y = a * (x * x) + d * (y * y) := by
  unfold quadForm
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem quadForm_scale_vec (k a b d x y : Int) :
    quadForm a b d (k * x) (k * y) = k * k * quadForm a b d x y := by
  unfold quadForm
  have hxx : (k * x) * (k * x) = k * k * (x * x) := by
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  have hyy : (k * y) * (k * y) = k * k * (y * y) := by
    rw [Int.mul_assoc k y (k * y), Int.mul_comm y (k * y), Int.mul_assoc k y y, <- Int.mul_assoc k k (y * y)]
  have hxy : (k * x) * (k * y) = k * k * (x * y) := by
    rw [Int.mul_assoc k x (k * y), Int.mul_comm x (k * y), Int.mul_assoc k y x, Int.mul_comm y x, <- Int.mul_assoc k k (x * y)]
  rw [hxx, hxy, hyy]
  rw [<- Int.mul_assoc a (k * k) (x * x), Int.mul_comm a (k * k), Int.mul_assoc (k * k) a (x * x)]
  rw [<- Int.mul_assoc b (k * k) (x * y), Int.mul_comm b (k * k), Int.mul_assoc (k * k) b (x * y)]
  rw [<- Int.mul_assoc 2 (k * k) (b * (x * y)), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (b * (x * y))]
  rw [<- Int.mul_assoc d (k * k) (y * y), Int.mul_comm d (k * k), Int.mul_assoc (k * k) d (y * y)]
  rw [<- Int.mul_add (k * k) (a * (x * x)) (2 * (b * (x * y))), <- Int.mul_add (k * k) _ (d * (y * y))]

theorem minorDet_symm (a b d : Int) : minorDet d b a = minorDet a b d := by
  unfold minorDet
  rw [Int.mul_comm d a]

theorem minorDet_even_b (a b d : Int) : minorDet a (-b) d = minorDet a b d := by
  unfold minorDet
  rw [Int.neg_mul_neg b b]

theorem minorDet_diag (a d : Int) : minorDet a 0 d = a * d := by
  unfold minorDet
  rw [Int.mul_zero, Int.sub_zero]

theorem minorDet_rank1 (k : Int) : minorDet k k k = 0 := by
  unfold minorDet
  exact Int.sub_self (k * k)

theorem minorDet_scale (c a b d : Int) : minorDet (c * a) (c * b) (c * d) = c * c * minorDet a b d := by
  unfold minorDet
  have hc : forall u v : Int, (c * u) * (c * v) = c * c * (u * v) := by
    intro u v
    rw [Int.mul_assoc c u (c * v), Int.mul_comm u (c * v), Int.mul_assoc c v u, Int.mul_comm v u, <- Int.mul_assoc c c (u * v)]
  rw [hc a d, hc b b, <- Int.mul_sub (c * c) (a * d) (b * b)]

theorem quadForm_rank1 (k x y : Int) : quadForm k k k x y = k * ((x + y) * (x + y)) := by
  unfold quadForm
  rw [Int.add_mul x y (x + y), Int.mul_add x x y, Int.mul_add y x y, Int.mul_comm y x]
  rw [<- Int.mul_assoc 2 k (x * y), Int.mul_comm 2 k, Int.mul_assoc k 2 (x * y)]
  rw [<- Int.mul_add k (x * x) (2 * (x * y)), <- Int.mul_add k (x * x + 2 * (x * y)) (y * y)]
  rw [Int.add_assoc (x * x) (x * y) (x * y + y * y), <- Int.add_assoc (x * y) (x * y) (y * y), <- Int.two_mul (x * y)]
  rw [Int.add_assoc (x * x) (2 * (x * y)) (y * y)]

theorem quadForm_mono_a {a1 a2 b d x y : Int} (ha : a1 <= a2) :
    quadForm a1 b d x y <= quadForm a2 b d x y := by
  unfold quadForm
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right ha (dia_sq_nonneg x)) _) _

theorem quadForm_mono_d {a b d1 d2 x y : Int} (hd : d1 <= d2) :
    quadForm a b d1 x y <= quadForm a b d2 x y := by
  unfold quadForm
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hd (dia_sq_nonneg y)) _

theorem quadForm_zero_y_sq_bound {a d x y : Int} (ha : 0 <= a) (hd : 0 <= d) :
    0 <= quadForm a 0 d x y := by
  rw [quadForm_diag]
  exact Int.add_nonneg (Int.mul_nonneg ha (dia_sq_nonneg x)) (Int.mul_nonneg hd (dia_sq_nonneg y))

theorem minorDet_pos_diag {a d : Int} (ha : 0 < a) (hd : 0 < d) : 0 < minorDet a 0 d := by
  rw [minorDet_diag]
  exact Int.mul_pos ha hd

end DiamagneticEigenfieldCoercivity
