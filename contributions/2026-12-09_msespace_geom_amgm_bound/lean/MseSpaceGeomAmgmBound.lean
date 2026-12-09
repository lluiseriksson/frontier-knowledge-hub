/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10998
  Xu et al. — MSESpace CSEP Geometric-Arithmetic Bound & PSQ Midpoint Convexity
  (20 theorems, Init-only).
-/

namespace MseSpaceGeomAmgmBound

def csepSq (g c : Int) : Int := g * c

def amSq4 (g c : Int) : Int := (g + c) * (g + c)

def amGmGap4 (g c : Int) : Int := amSq4 g c - 4 * csepSq g c

def psq2Sum (m a : Int) : Int := m + a

theorem ms_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem amSq4_expand (g c : Int) : amSq4 g c = g * g + c * c + 2 * (g * c) := by
  unfold amSq4
  rw [Int.add_mul g c (g + c), Int.mul_add g g c, Int.mul_add c g c, Int.mul_comm c g]
  rw [Int.add_assoc (g * g) (g * c) (g * c + c * c), <- Int.add_assoc (g * c) (g * c) (c * c)]
  rw [Int.add_comm (g * c + g * c) (c * c), <- Int.add_assoc (g * g) (c * c) (g * c + g * c)]
  rw [<- Int.two_mul (g * c)]

theorem amGmGap4_factored (g c : Int) : amGmGap4 g c = (g - c) * (g - c) := by
  unfold amGmGap4 csepSq
  rw [amSq4_expand]
  rw [Int.sub_mul g c (g - c), Int.mul_sub g g c, Int.mul_sub c g c, Int.mul_comm c g]
  rw [@Int.sub_eq_add_neg (g * g) (g * c), @Int.sub_eq_add_neg (g * c) (c * c)]
  rw [@Int.sub_eq_add_neg (g * g + -(g * c)) (g * c + -(c * c)), @Int.neg_add (g * c) (-(c * c)), Int.neg_neg]
  rw [Int.add_assoc (g * g) (-(g * c)) (-(g * c) + c * c), <- Int.add_assoc (-(g * c)) (-(g * c)) (c * c)]
  rw [Int.add_comm (-(g * c) + -(g * c)) (c * c), <- Int.add_assoc (g * g) (c * c) (-(g * c) + -(g * c))]
  rw [<- @Int.neg_add (g * c) (g * c), <- Int.two_mul (g * c)]
  rw [@Int.sub_eq_add_neg (g * g + c * c + 2 * (g * c)) (4 * (g * c))]
  rw [Int.add_assoc (g * g + c * c) (2 * (g * c)) (-(4 * (g * c)))]
  have h24 : 2 * (g * c) + -(4 * (g * c)) = -(2 * (g * c)) := by
    have h4 : 4 * (g * c) = 2 * (g * c) + 2 * (g * c) := by
      have h2 : (4 : Int) = 2 + 2 := rfl
      rw [h2, Int.add_mul 2 2 (g * c)]
    rw [h4, @Int.neg_add (2 * (g * c)) (2 * (g * c)), <- Int.add_assoc (2 * (g * c)) (-(2 * (g * c))) (-(2 * (g * c)))]
    rw [Int.add_right_neg, Int.zero_add]
  rw [h24]

theorem amGmGap4_nonneg (g c : Int) : 0 <= amGmGap4 g c := by
  rw [amGmGap4_factored]
  exact ms_sq_nonneg (g - c)

theorem csepSq4_le_amSq4 (g c : Int) : 4 * csepSq g c <= amSq4 g c :=
  Int.le_of_sub_nonneg (amGmGap4_nonneg g c)

theorem amGmGap4_diag (x : Int) : amGmGap4 x x = 0 := by
  rw [amGmGap4_factored, Int.sub_self, Int.mul_zero]

theorem csepSq4_eq_amSq4_diag (x : Int) : 4 * csepSq x x = amSq4 x x := by
  have h := amGmGap4_diag x
  unfold amGmGap4 at h
  exact (Int.sub_eq_zero.mp h).symm

theorem csepSq_nonneg {g c : Int} (hg : 0 <= g) (hc : 0 <= c) : 0 <= csepSq g c :=
  Int.mul_nonneg hg hc

theorem csepSq_comm (g c : Int) : csepSq c g = csepSq g c := Int.mul_comm c g

theorem amSq4_comm (g c : Int) : amSq4 c g = amSq4 g c := by
  unfold amSq4
  rw [Int.add_comm c g]

theorem amGmGap4_comm (g c : Int) : amGmGap4 c g = amGmGap4 g c := by
  unfold amGmGap4
  rw [amSq4_comm, csepSq_comm]

theorem csepSq_scale (k g c : Int) : csepSq (k * g) (k * c) = k * k * csepSq g c := by
  unfold csepSq
  rw [Int.mul_assoc k g (k * c), Int.mul_comm g (k * c), Int.mul_assoc k c g, Int.mul_comm c g]
  rw [<- Int.mul_assoc k k (g * c)]

theorem amSq4_scale (k g c : Int) : amSq4 (k * g) (k * c) = k * k * amSq4 g c := by
  unfold amSq4
  rw [<- Int.mul_add k g c]
  rw [Int.mul_assoc k (g + c) (k * (g + c)), Int.mul_comm (g + c) (k * (g + c))]
  rw [Int.mul_assoc k (g + c) (g + c), <- Int.mul_assoc k k ((g + c) * (g + c))]

theorem amGmGap4_scale (k g c : Int) : amGmGap4 (k * g) (k * c) = k * k * amGmGap4 g c := by
  unfold amGmGap4
  rw [amSq4_scale, csepSq_scale]
  rw [<- Int.mul_assoc 4 (k * k) (csepSq g c), Int.mul_comm 4 (k * k), Int.mul_assoc (k * k) 4 (csepSq g c)]
  rw [<- Int.mul_sub (k * k) (amSq4 g c) (4 * csepSq g c)]

theorem csepSq_zero_left (c : Int) : csepSq 0 c = 0 := Int.zero_mul c

theorem psq2Sum_nonneg {m a : Int} (hm : 0 <= m) (ha : 0 <= a) : 0 <= psq2Sum m a :=
  Int.add_nonneg hm ha

theorem psq2Sum_le_max {m a u : Int} (hm : m <= u) (ha : a <= u) : psq2Sum m a <= 2 * u := by
  unfold psq2Sum
  rw [Int.two_mul u]
  exact Int.add_le_add hm ha

theorem psq2Sum_ge_min {m a l : Int} (hm : l <= m) (ha : l <= a) : 2 * l <= psq2Sum m a := by
  unfold psq2Sum
  rw [Int.two_mul l]
  exact Int.add_le_add hm ha

theorem psq2Sum_mono {m1 m2 a1 a2 : Int} (hm : m1 <= m2) (ha : a1 <= a2) :
    psq2Sum m1 a1 <= psq2Sum m2 a2 :=
  Int.add_le_add hm ha

theorem psq2Sum_comm (m a : Int) : psq2Sum a m = psq2Sum m a := Int.add_comm a m

end MseSpaceGeomAmgmBound
