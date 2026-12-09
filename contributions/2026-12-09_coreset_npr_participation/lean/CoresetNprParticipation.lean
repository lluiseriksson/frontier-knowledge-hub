/-
  arXiv:2612.10905 — Concept-Aware Coreset Selection NPR Spectral Bounds & Budget Conservation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CoresetNprParticipation

def nprNum2 (a b : Int) : Int := (a + b) * (a + b)

def nprDen2 (a b : Int) : Int := 2 * (a * a + b * b)

def nprNum3 (a b c : Int) : Int := (a + b + c) * (a + b + c)

def nprDen3 (a b c : Int) : Int := 3 * (a * a + b * b + c * c)

def budgetSlack (n b : Int) : Int := n - b

theorem cs_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem sq_sum_expand (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [<- Int.two_mul (a * b), Int.add_comm (2 * (a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (2 * (a * b))]

theorem sq_diff_expand (a b : Int) : (a - b) * (a - b) = a * a + b * b - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem two_mul_le_sq_sum (a b : Int) : 2 * (a * b) <= a * a + b * b := by
  have h := cs_sq_nonneg (a - b)
  rw [sq_diff_expand a b] at h
  exact Int.le_of_sub_nonneg h

theorem npr2_id (a b : Int) : nprNum2 a b + (a - b) * (a - b) = nprDen2 a b := by
  unfold nprNum2 nprDen2
  rw [sq_sum_expand a b, sq_diff_expand a b, Int.two_mul (a * a + b * b)]
  rw [@Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
  rw [Int.add_assoc (a * a + b * b) (2 * (a * b)) (a * a + b * b + -(2 * (a * b)))]
  rw [Int.add_comm (a * a + b * b) (-(2 * (a * b)))]
  rw [<- Int.add_assoc (2 * (a * b)) (-(2 * (a * b))) (a * a + b * b), Int.add_right_neg, Int.zero_add]

theorem nprNum2_le_den (a b : Int) : nprNum2 a b <= nprDen2 a b := by
  rw [<- npr2_id a b]
  have h := Int.add_le_add_left (cs_sq_nonneg (a - b)) (nprNum2 a b)
  rw [Int.add_zero] at h
  exact h

theorem npr2_isotropic (a : Int) : nprNum2 a a = nprDen2 a a := by
  have h := npr2_id a a
  rw [Int.sub_self, Int.mul_zero, Int.add_zero] at h
  exact h

theorem nprNum2_nonneg (a b : Int) : 0 <= nprNum2 a b := cs_sq_nonneg (a + b)

theorem nprDen2_nonneg (a b : Int) : 0 <= nprDen2 a b :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.add_nonneg (cs_sq_nonneg a) (cs_sq_nonneg b))

theorem nprNum2_comm (a b : Int) : nprNum2 b a = nprNum2 a b := by
  unfold nprNum2
  rw [Int.add_comm b a]

theorem nprDen2_comm (a b : Int) : nprDen2 b a = nprDen2 a b := by
  unfold nprDen2
  rw [Int.add_comm (b * b) (a * a)]

theorem nprNum2_scale (k a b : Int) : nprNum2 (k * a) (k * b) = k * k * nprNum2 a b := by
  unfold nprNum2
  rw [<- Int.mul_add k a b]
  rw [Int.mul_assoc k (a + b) (k * (a + b)), Int.mul_comm (a + b) (k * (a + b))]
  rw [Int.mul_assoc k (a + b) (a + b), <- Int.mul_assoc k k ((a + b) * (a + b))]

theorem nprDen2_scale (k a b : Int) : nprDen2 (k * a) (k * b) = k * k * nprDen2 a b := by
  unfold nprDen2
  have hf : forall x : Int, (k * x) * (k * x) = (k * k) * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf a, hf b, <- Int.mul_add (k * k) (a * a) (b * b)]
  rw [<- Int.mul_assoc 2 (k * k) (a * a + b * b), Int.mul_comm 2 (k * k), Int.mul_assoc (k * k) 2 (a * a + b * b)]

theorem nprNum3_le_den (a b c : Int) : nprNum3 a b c <= nprDen3 a b c := by
  unfold nprNum3 nprDen3
  rw [sq_sum_expand (a + b) c, sq_sum_expand a b, Int.add_mul a b c, Int.mul_add 2 (a * c) (b * c)]
  have h1 := two_mul_le_sq_sum a b
  have h2 := two_mul_le_sq_sum a c
  have h3 := two_mul_le_sq_sum b c
  have h123 := Int.add_le_add h1 (Int.add_le_add h2 h3)
  have hall := Int.add_le_add (Int.add_le_add (Int.le_refl (a * a)) (Int.le_refl (b * b))) (Int.add_le_add (Int.le_refl (c * c)) h123)
  have reordL : forall x1 x2 x3 t1 t2 t3 : Int,
      x1 + x2 + t1 + x3 + (t2 + t3) = (x1 + x2) + (x3 + (t1 + (t2 + t3))) := by
    intro x1 x2 x3 t1 t2 t3
    rw [Int.add_assoc (x1 + x2) t1 x3, Int.add_comm t1 x3, <- Int.add_assoc (x1 + x2) x3 t1]
    rw [Int.add_assoc (x1 + x2 + x3) t1 (t2 + t3), Int.add_assoc (x1 + x2) x3 (t1 + (t2 + t3))]
  have reordR : forall x1 x2 x3 : Int,
      (x1 + x2) + (x3 + ((x1 + x2) + ((x1 + x3) + (x2 + x3)))) = 3 * (x1 + x2 + x3) := by
    intro x1 x2 x3
    have h3x : 3 * (x1 + x2 + x3) = (x1 + x2 + x3) + ((x1 + x2 + x3) + (x1 + x2 + x3)) := by
      have h : (3 : Int) = 1 + (1 + 1) := rfl
      rw [h, Int.add_mul 1 (1 + 1) (x1 + x2 + x3), Int.add_mul 1 1 (x1 + x2 + x3), Int.one_mul]
    have hpair : (x1 + x2) + ((x1 + x3) + (x2 + x3)) = (x1 + x2 + x3) + (x1 + x2 + x3) := by
      rw [Int.add_assoc x1 x3 (x2 + x3), Int.add_comm x3 (x2 + x3)]
      rw [<- Int.add_assoc x1 (x2 + x3) x3, <- Int.add_assoc x1 x2 x3]
      rw [<- Int.add_assoc (x1 + x2) ((x1 + x2) + x3) x3]
      rw [Int.add_comm (x1 + x2) ((x1 + x2) + x3)]
      rw [Int.add_assoc ((x1 + x2) + x3) (x1 + x2) x3]
    rw [h3x, hpair, <- Int.add_assoc (x1 + x2) x3 ((x1 + x2 + x3) + (x1 + x2 + x3))]
  rw [reordL (a * a) (b * b) (c * c) (2 * (a * b)) (2 * (a * c)) (2 * (b * c))]
  rw [<- reordR (a * a) (b * b) (c * c)]
  exact hall

theorem npr3_isotropic (a : Int) : nprNum3 a a a = nprDen3 a a a := by
  unfold nprNum3 nprDen3
  have h1 : a + a + a = 3 * a := by
    have h : (3 : Int) = 1 + (1 + 1) := rfl
    rw [h, Int.add_mul 1 (1 + 1) a, Int.add_mul 1 1 a, Int.one_mul, <- Int.add_assoc a a a]
  have h2 : a * a + a * a + a * a = 3 * (a * a) := by
    have h : (3 : Int) = 1 + (1 + 1) := rfl
    rw [h, Int.add_mul 1 (1 + 1) (a * a), Int.add_mul 1 1 (a * a), Int.one_mul, <- Int.add_assoc (a * a) (a * a) (a * a)]
  rw [h1, h2]
  rw [Int.mul_assoc 3 a (3 * a), Int.mul_comm a (3 * a), Int.mul_assoc 3 a a, <- Int.mul_assoc 3 3 (a * a)]

theorem nprNum3_nonneg (a b c : Int) : 0 <= nprNum3 a b c := cs_sq_nonneg (a + b + c)

theorem nprDen3_nonneg (a b c : Int) : 0 <= nprDen3 a b c :=
  Int.mul_nonneg (by decide : (0 : Int) <= 3) (Int.add_nonneg (Int.add_nonneg (cs_sq_nonneg a) (cs_sq_nonneg b)) (cs_sq_nonneg c))

theorem budgetSlack_nonneg {n b : Int} (h : b <= n) : 0 <= budgetSlack n b :=
  Int.sub_nonneg_of_le h

theorem budgetSlack_full (n : Int) : budgetSlack n n = 0 := Int.sub_self n

theorem budgetSlack_anti_b {n b1 b2 : Int} (h : b1 <= b2) :
    budgetSlack n b2 <= budgetSlack n b1 := by
  unfold budgetSlack
  rw [@Int.sub_eq_add_neg n b2, @Int.sub_eq_add_neg n b1]
  exact Int.add_le_add_left (Int.neg_le_neg h) n

end CoresetNprParticipation
