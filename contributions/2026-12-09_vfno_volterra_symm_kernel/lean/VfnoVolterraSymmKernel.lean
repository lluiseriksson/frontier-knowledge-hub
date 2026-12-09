/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11041
  Zhang et al. — VFNO Volterra Bilinear Kernel Symmetrization Invariance
  (20 theorems, Init-only).
-/

namespace VfnoVolterraSymmKernel

def voltForm (h11 h12 h21 h22 v1 v2 : Int) : Int :=
  h11 * (v1 * v1) + h12 * (v1 * v2) + h21 * (v2 * v1) + h22 * (v2 * v2)

def voltSymDouble (h11 h12 h21 h22 v1 v2 : Int) : Int :=
  voltForm (2 * h11) (h12 + h21) (h12 + h21) (2 * h22) v1 v2

def voltSkewDouble (h12 h21 v1 v2 : Int) : Int :=
  voltForm 0 (h12 - h21) (h21 - h12) 0 v1 v2

theorem volt_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem voltSymDouble_eq_twice (h11 h12 h21 h22 v1 v2 : Int) :
    voltSymDouble h11 h12 h21 h22 v1 v2 = 2 * voltForm h11 h12 h21 h22 v1 v2 := by
  unfold voltSymDouble voltForm
  rw [Int.mul_comm v2 v1]
  rw [Int.add_mul h12 h21 (v1 * v2)]
  rw [Int.mul_assoc 2 h11 (v1 * v1), Int.mul_assoc 2 h22 (v2 * v2)]
  rw [Int.mul_add 2 (h11 * (v1 * v1) + h12 * (v1 * v2) + h21 * (v1 * v2)) (h22 * (v2 * v2))]
  rw [Int.mul_add 2 (h11 * (v1 * v1) + h12 * (v1 * v2)) (h21 * (v1 * v2))]
  rw [Int.mul_add 2 (h11 * (v1 * v1)) (h12 * (v1 * v2))]
  rw [Int.two_mul (h12 * (v1 * v2)), Int.two_mul (h21 * (v1 * v2))]
  rw [Int.add_assoc (2 * (h11 * (v1 * v1))) (h12 * (v1 * v2) + h21 * (v1 * v2)) (h12 * (v1 * v2) + h21 * (v1 * v2))]
  rw [Int.add_assoc (h12 * (v1 * v2)) (h21 * (v1 * v2)) (h12 * (v1 * v2) + h21 * (v1 * v2))]
  rw [Int.add_comm (h21 * (v1 * v2)) (h12 * (v1 * v2) + h21 * (v1 * v2))]
  rw [Int.add_assoc (h12 * (v1 * v2)) (h21 * (v1 * v2)) (h21 * (v1 * v2))]
  rw [<- Int.add_assoc (h12 * (v1 * v2)) (h12 * (v1 * v2)) (h21 * (v1 * v2) + h21 * (v1 * v2))]
  rw [<- Int.add_assoc (2 * (h11 * (v1 * v1))) (h12 * (v1 * v2) + h12 * (v1 * v2)) (h21 * (v1 * v2) + h21 * (v1 * v2))]

theorem voltSkewDouble_zero (h12 h21 v1 v2 : Int) :
    voltSkewDouble h12 h21 v1 v2 = 0 := by
  unfold voltSkewDouble voltForm
  rw [Int.zero_mul, Int.zero_mul, Int.zero_add, Int.add_zero, Int.mul_comm v2 v1]
  rw [<- Int.add_mul (h12 - h21) (h21 - h12) (v1 * v2)]
  have hz : (h12 - h21) + (h21 - h12) = 0 := by
    rw [@Int.sub_eq_add_neg h12 h21, @Int.sub_eq_add_neg h21 h12]
    rw [Int.add_assoc h12 (-h21) (h21 + -h12), <- Int.add_assoc (-h21) h21 (-h12)]
    rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]
  rw [hz, Int.zero_mul]

theorem voltForm_transpose (h11 h12 h21 h22 v1 v2 : Int) :
    voltForm h11 h21 h12 h22 v1 v2 = voltForm h11 h12 h21 h22 v1 v2 := by
  unfold voltForm
  rw [Int.mul_comm v2 v1]
  rw [Int.add_assoc (h11 * (v1 * v1)) (h21 * (v1 * v2)) (h12 * (v1 * v2))]
  rw [Int.add_comm (h21 * (v1 * v2)) (h12 * (v1 * v2))]
  rw [<- Int.add_assoc (h11 * (v1 * v1)) (h12 * (v1 * v2)) (h21 * (v1 * v2))]

theorem voltForm_anti_zero (k v1 v2 : Int) : voltForm 0 k (-k) 0 v1 v2 = 0 := by
  have h := voltSkewDouble_zero k 0 v1 v2
  unfold voltSkewDouble at h
  rw [Int.sub_zero, Int.zero_sub] at h
  exact h

theorem voltForm_scale_v (c h11 h12 h21 h22 v1 v2 : Int) :
    voltForm h11 h12 h21 h22 (c * v1) (c * v2) = c * c * voltForm h11 h12 h21 h22 v1 v2 := by
  unfold voltForm
  have hk : forall a b : Int, (c * a) * (c * b) = c * c * (a * b) := by
    intro a b
    rw [Int.mul_assoc c a (c * b), Int.mul_comm a (c * b), Int.mul_assoc c b a, Int.mul_comm b a, <- Int.mul_assoc c c (a * b)]
  rw [hk v1 v1, hk v1 v2, hk v2 v1, hk v2 v2]
  rw [<- Int.mul_assoc h11 (c * c) _, Int.mul_comm h11 (c * c), Int.mul_assoc (c * c) h11 _]
  rw [<- Int.mul_assoc h12 (c * c) _, Int.mul_comm h12 (c * c), Int.mul_assoc (c * c) h12 _]
  rw [<- Int.mul_assoc h21 (c * c) _, Int.mul_comm h21 (c * c), Int.mul_assoc (c * c) h21 _]
  rw [<- Int.mul_assoc h22 (c * c) _, Int.mul_comm h22 (c * c), Int.mul_assoc (c * c) h22 _]
  rw [<- Int.mul_add (c * c) _ _, <- Int.mul_add (c * c) _ _, <- Int.mul_add (c * c) _ _]

theorem voltForm_even_v (h11 h12 h21 h22 v1 v2 : Int) :
    voltForm h11 h12 h21 h22 (-v1) (-v2) = voltForm h11 h12 h21 h22 v1 v2 := by
  unfold voltForm
  rw [Int.neg_mul_neg v1 v1, Int.neg_mul_neg v1 v2, Int.neg_mul_neg v2 v1, Int.neg_mul_neg v2 v2]

theorem voltForm_diag (h11 h22 v1 v2 : Int) :
    voltForm h11 0 0 h22 v1 v2 = h11 * (v1 * v1) + h22 * (v2 * v2) := by
  unfold voltForm
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem voltForm_diag_nonneg {h11 h22 v1 v2 : Int} (h1 : 0 <= h11) (h2 : 0 <= h22) :
    0 <= voltForm h11 0 0 h22 v1 v2 := by
  rw [voltForm_diag]
  exact Int.add_nonneg (Int.mul_nonneg h1 (volt_sq_nonneg v1)) (Int.mul_nonneg h2 (volt_sq_nonneg v2))

theorem voltForm_zero_v (h11 h12 h21 h22 : Int) : voltForm h11 h12 h21 h22 0 0 = 0 := by
  unfold voltForm
  rw [Int.mul_zero 0, Int.mul_zero h11, Int.mul_zero h12, Int.mul_zero h21, Int.mul_zero h22]
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem voltForm_zero_k (v1 v2 : Int) : voltForm 0 0 0 0 v1 v2 = 0 := by
  unfold voltForm
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero, Int.add_zero]

theorem voltForm_rank1 (a b v1 v2 : Int) :
    voltForm (a * a) (a * b) (b * a) (b * b) v1 v2 = (a * v1 + b * v2) * (a * v1 + b * v2) := by
  unfold voltForm
  rw [Int.add_mul (a * v1) (b * v2) (a * v1 + b * v2)]
  rw [Int.mul_add (a * v1) (a * v1) (b * v2), Int.mul_add (b * v2) (a * v1) (b * v2)]
  have h1 : (a * a) * (v1 * v1) = (a * v1) * (a * v1) := by
    rw [Int.mul_assoc a v1 (a * v1), Int.mul_comm v1 (a * v1), Int.mul_assoc a v1 v1, <- Int.mul_assoc a a (v1 * v1)]
  have h2 : (a * b) * (v1 * v2) = (a * v1) * (b * v2) := by
    rw [Int.mul_assoc a v1 (b * v2), Int.mul_comm v1 (b * v2), Int.mul_assoc b v2 v1, Int.mul_comm v2 v1]
    rw [<- Int.mul_assoc a b (v1 * v2)]
  have h3 : (b * a) * (v2 * v1) = (b * v2) * (a * v1) := by
    rw [Int.mul_assoc b v2 (a * v1), Int.mul_comm v2 (a * v1), Int.mul_assoc a v1 v2, Int.mul_comm v1 v2]
    rw [<- Int.mul_assoc b a (v2 * v1)]
  have h4 : (b * b) * (v2 * v2) = (b * v2) * (b * v2) := by
    rw [Int.mul_assoc b v2 (b * v2), Int.mul_comm v2 (b * v2), Int.mul_assoc b v2 v2, <- Int.mul_assoc b b (v2 * v2)]
  rw [h1, h2, h3, h4, Int.add_assoc ((a * v1) * (a * v1) + (a * v1) * (b * v2)) ((b * v2) * (a * v1)) ((b * v2) * (b * v2))]

theorem voltForm_rank1_nonneg (a b v1 v2 : Int) :
    0 <= voltForm (a * a) (a * b) (b * a) (b * b) v1 v2 := by
  rw [voltForm_rank1]
  exact volt_sq_nonneg (a * v1 + b * v2)

theorem voltForm_add_kernels (a11 a12 a21 a22 b11 b12 b21 b22 v1 v2 : Int) :
    voltForm (a11 + b11) (a12 + b12) (a21 + b21) (a22 + b22) v1 v2 =
      voltForm a11 a12 a21 a22 v1 v2 + voltForm b11 b12 b21 b22 v1 v2 := by
  unfold voltForm
  rw [Int.add_mul a11 b11 (v1 * v1), Int.add_mul a12 b12 (v1 * v2)]
  rw [Int.add_mul a21 b21 (v2 * v1), Int.add_mul a22 b22 (v2 * v2)]
  have hs : forall x1 y1 x2 y2 : Int, (x1 + y1) + (x2 + y2) = (x1 + x2) + (y1 + y2) := by
    intro x1 y1 x2 y2
    rw [Int.add_assoc x1 y1 (x2 + y2), Int.add_comm y1 (x2 + y2), Int.add_assoc x2 y2 y1]
    rw [Int.add_comm y2 y1, <- Int.add_assoc x1 x2 (y1 + y2)]
  rw [hs (a11 * (v1 * v1)) (b11 * (v1 * v1)) (a12 * (v1 * v2)) (b12 * (v1 * v2))]
  rw [hs (a11 * (v1 * v1) + a12 * (v1 * v2)) (b11 * (v1 * v1) + b12 * (v1 * v2)) (a21 * (v2 * v1)) (b21 * (v2 * v1))]
  rw [hs (a11 * (v1 * v1) + a12 * (v1 * v2) + a21 * (v2 * v1)) (b11 * (v1 * v1) + b12 * (v1 * v2) + b21 * (v2 * v1)) (a22 * (v2 * v2)) (b22 * (v2 * v2))]

theorem voltForm_scale_k (c h11 h12 h21 h22 v1 v2 : Int) :
    voltForm (c * h11) (c * h12) (c * h21) (c * h22) v1 v2 = c * voltForm h11 h12 h21 h22 v1 v2 := by
  unfold voltForm
  rw [Int.mul_assoc c h11 _, Int.mul_assoc c h12 _, Int.mul_assoc c h21 _, Int.mul_assoc c h22 _]
  rw [<- Int.mul_add c _ _, <- Int.mul_add c _ _, <- Int.mul_add c _ _]

theorem voltSymDouble_symm_args (h11 h12 h21 h22 v1 v2 : Int) :
    voltSymDouble h11 h21 h12 h22 v1 v2 = voltSymDouble h11 h12 h21 h22 v1 v2 := by
  unfold voltSymDouble
  rw [Int.add_comm h21 h12]

theorem voltSymDouble_zero_skew_split (h11 h12 h21 h22 v1 v2 : Int) :
    voltSymDouble h11 h12 h21 h22 v1 v2 + voltSkewDouble h12 h21 v1 v2 = 2 * voltForm h11 h12 h21 h22 v1 v2 := by
  rw [voltSkewDouble_zero, Int.add_zero, voltSymDouble_eq_twice]

theorem voltForm_mono_h11 {a1 a2 h12 h21 h22 v1 v2 : Int} (h : a1 <= a2) :
    voltForm a1 h12 h21 h22 v1 v2 <= voltForm a2 h12 h21 h22 v1 v2 := by
  unfold voltForm
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right h (volt_sq_nonneg v1)) _) _) _

theorem voltForm_mono_h22 {h11 h12 h21 b1 b2 v1 v2 : Int} (h : b1 <= b2) :
    voltForm h11 h12 h21 b1 v1 v2 <= voltForm h11 h12 h21 b2 v1 v2 := by
  unfold voltForm
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h (volt_sq_nonneg v2)) _

theorem voltForm_const_diag (h v1 v2 : Int) :
    voltForm h 0 0 h v1 v2 = h * (v1 * v1 + v2 * v2) := by
  rw [voltForm_diag, <- Int.mul_add h (v1 * v1) (v2 * v2)]

end VfnoVolterraSymmKernel
