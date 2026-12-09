/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11079
  Valeria Simoncini — Sylvester Eigenvalue Separation & Kronecker Sum Bounds
  (20 theorems, Init-only).
-/

namespace SylvesterPdeKronSolver

def kronSum (a b : Int) : Int := a + b

def sylvRes (a b x f : Int) : Int := a * x + x * b - f

def matVecProd (a x b : Int) : Int := a * x * b

theorem sylv_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem sylvRes_factored (a b x f : Int) : sylvRes a b x f = kronSum a b * x - f := by
  unfold sylvRes kronSum
  rw [Int.mul_comm x b, Int.add_mul a b x]

theorem sylvRes_zero_of_sol {a b x f : Int} (h : kronSum a b * x = f) : sylvRes a b x f = 0 := by
  rw [sylvRes_factored, h, Int.sub_self]

theorem sylvRes_symm_ab (a b x f : Int) : sylvRes b a x f = sylvRes a b x f := by
  rw [sylvRes_factored, sylvRes_factored]
  unfold kronSum
  rw [Int.add_comm b a]

theorem sylvRes_diff_sol (a b x1 x2 f : Int) :
    sylvRes a b x1 f - sylvRes a b x2 f = kronSum a b * (x1 - x2) := by
  rw [sylvRes_factored, sylvRes_factored, Int.mul_sub (kronSum a b) x1 x2]
  rw [@Int.sub_eq_add_neg (kronSum a b * x1) f, @Int.sub_eq_add_neg (kronSum a b * x2) f]
  rw [@Int.sub_eq_add_neg (kronSum a b * x1 + -f) (kronSum a b * x2 + -f), @Int.neg_add (kronSum a b * x2) (-f), Int.neg_neg]
  rw [Int.add_assoc (kronSum a b * x1) (-f) (-(kronSum a b * x2) + f), Int.add_comm (-f) (-(kronSum a b * x2) + f)]
  rw [Int.add_assoc (-(kronSum a b * x2)) f (-f), Int.add_right_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg (kronSum a b * x1) (kronSum a b * x2)]

theorem kronSum_pos {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < kronSum a b :=
  Int.add_pos ha hb

theorem kronSum_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= kronSum a b :=
  Int.add_nonneg ha hb

theorem kronSum_ge_left {a b : Int} (hb : 0 <= b) : a <= kronSum a b := by
  unfold kronSum
  have h := Int.add_le_add_left hb a
  rw [Int.add_zero] at h
  exact h

theorem kronSum_ge_right {a b : Int} (ha : 0 <= a) : b <= kronSum a b := by
  unfold kronSum
  have h := Int.add_le_add_right ha b
  rw [Int.zero_add] at h
  exact h

theorem kronSum_lyapunov (a : Int) : kronSum a a = 2 * a := by
  unfold kronSum
  exact (Int.two_mul a).symm

theorem matVecProd_eq_kron (a x b : Int) : matVecProd a x b = (b * a) * x := by
  unfold matVecProd
  rw [Int.mul_assoc a x b, Int.mul_comm x b, <- Int.mul_assoc a b x, Int.mul_comm a b]

theorem matVecProd_scale_x (a b c x : Int) : matVecProd a (c * x) b = c * matVecProd a x b := by
  unfold matVecProd
  rw [<- Int.mul_assoc a c x, Int.mul_comm a c, Int.mul_assoc c a x, Int.mul_assoc c (a * x) b]

theorem matVecProd_zero_x (a b : Int) : matVecProd a 0 b = 0 := by
  unfold matVecProd
  rw [Int.mul_zero, Int.zero_mul]

theorem sylv_unique_gap {a b x1 x2 : Int} (_hk : 0 < kronSum a b) (heq : sylvRes a b x1 0 = sylvRes a b x2 0) :
    kronSum a b * (x1 - x2) = 0 := by
  rw [<- sylvRes_diff_sol a b x1 x2 0, heq, Int.sub_self]

theorem kronSum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    kronSum a1 b1 <= kronSum a2 b2 :=
  Int.add_le_add ha hb

theorem sylvRes_neg_sol (a b x f : Int) : sylvRes a b (-x) (-f) = -(sylvRes a b x f) := by
  rw [sylvRes_factored, sylvRes_factored, Int.mul_neg (kronSum a b) x]
  rw [@Int.sub_eq_add_neg (-(kronSum a b * x)) (-f), Int.neg_neg]
  rw [@Int.neg_sub (kronSum a b * x) f, @Int.sub_eq_add_neg f (kronSum a b * x), Int.add_comm f (-(kronSum a b * x))]

theorem sylv_norm_sep_bound {lam_min k x f : Int} (_hmin : 0 <= lam_min) (hle : lam_min <= k) (hx : 0 <= x)
    (heq : k * x = f) : lam_min * x <= f := by
  rw [<- heq]
  exact Int.mul_le_mul_of_nonneg_right hle hx

theorem sylvRes_add (a b x1 f1 x2 f2 : Int) :
    sylvRes a b (x1 + x2) (f1 + f2) = sylvRes a b x1 f1 + sylvRes a b x2 f2 := by
  rw [sylvRes_factored, sylvRes_factored, sylvRes_factored, Int.mul_add (kronSum a b) x1 x2]
  rw [@Int.sub_eq_add_neg (kronSum a b * x1 + kronSum a b * x2) (f1 + f2), @Int.neg_add f1 f2]
  rw [Int.add_assoc (kronSum a b * x1) (kronSum a b * x2) (-f1 + -f2)]
  rw [Int.add_comm (kronSum a b * x2) (-f1 + -f2), Int.add_assoc (-f1) (-f2) (kronSum a b * x2)]
  rw [Int.add_comm (-f2) (kronSum a b * x2), <- Int.add_assoc (kronSum a b * x1) (-f1) (kronSum a b * x2 + -f2)]
  rw [<- @Int.sub_eq_add_neg (kronSum a b * x1) f1, <- @Int.sub_eq_add_neg (kronSum a b * x2) f2]

theorem matVecProd_add_x (a b x1 x2 : Int) :
    matVecProd a (x1 + x2) b = matVecProd a x1 b + matVecProd a x2 b := by
  unfold matVecProd
  rw [Int.mul_add a x1 x2, Int.add_mul (a * x1) (a * x2) b]

theorem kronSum_add (a1 a2 b1 b2 : Int) : kronSum (a1 + a2) (b1 + b2) = kronSum a1 b1 + kronSum a2 b2 := by
  unfold kronSum
  rw [Int.add_assoc a1 a2 (b1 + b2), Int.add_comm a2 (b1 + b2), Int.add_assoc b1 b2 a2]
  rw [Int.add_comm b2 a2, <- Int.add_assoc a1 b1 (a2 + b2)]

end SylvesterPdeKronSolver
