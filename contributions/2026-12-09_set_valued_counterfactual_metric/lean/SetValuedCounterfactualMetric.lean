/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11051
  de Souza, Marsala & Imoussaten — Set-Valued Classifier Symmetric Difference & Inclusion Laws
  (20 theorems, Init-only).
-/

namespace SetValuedCounterfactualMetric

def symDiffCard (a b inter : Int) : Int := a + b - 2 * inter

def unionCard (a b inter : Int) : Int := a + b - inter

theorem symDiffCard_symm (a b inter : Int) : symDiffCard b a inter = symDiffCard a b inter := by
  unfold symDiffCard
  rw [Int.add_comm b a]

theorem unionCard_symm (a b inter : Int) : unionCard b a inter = unionCard a b inter := by
  unfold unionCard
  rw [Int.add_comm b a]

theorem symDiff_plus_inter_eq_union (a b inter : Int) :
    symDiffCard a b inter + inter = unionCard a b inter := by
  unfold symDiffCard unionCard
  rw [Int.two_mul inter, @Int.sub_eq_add_neg (a + b) (inter + inter), @Int.neg_add inter inter]
  rw [Int.add_assoc (a + b) (-inter + -inter) inter, Int.add_assoc (-inter) (-inter) inter]
  rw [Int.add_left_neg, Int.add_zero, <- @Int.sub_eq_add_neg (a + b) inter]

theorem symDiff_le_union {a b inter : Int} (hi : 0 <= inter) :
    symDiffCard a b inter <= unionCard a b inter := by
  rw [<- symDiff_plus_inter_eq_union a b inter]
  have h := Int.add_le_add_left hi (symDiffCard a b inter)
  rw [Int.add_zero] at h
  exact h

theorem union_le_sum {a b inter : Int} (hi : 0 <= inter) : unionCard a b inter <= a + b := by
  unfold unionCard
  have h := Int.sub_le_sub_left hi (a + b)
  rw [Int.sub_zero] at h
  exact h

theorem symDiff_le_sum {a b inter : Int} (hi : 0 <= inter) : symDiffCard a b inter <= a + b :=
  Int.le_trans (symDiff_le_union hi) (union_le_sum hi)

theorem symDiff_disjoint (a b : Int) : symDiffCard a b 0 = a + b := by
  unfold symDiffCard
  rw [Int.mul_zero, Int.sub_zero]

theorem union_disjoint (a b : Int) : unionCard a b 0 = a + b := by
  unfold unionCard
  exact Int.sub_zero (a + b)

theorem symDiff_identical (a : Int) : symDiffCard a a a = 0 := by
  unfold symDiffCard
  rw [Int.two_mul, Int.sub_self]

theorem union_identical (a : Int) : unionCard a a a = a := by
  unfold unionCard
  exact Int.add_sub_cancel a a

theorem symDiff_subset_left {a b : Int} : symDiffCard a b a = b - a := by
  unfold symDiffCard
  rw [Int.two_mul a, @Int.sub_eq_add_neg (a + b) (a + a), @Int.neg_add a a]
  rw [Int.add_comm a b, Int.add_assoc b a (-a + -a), <- Int.add_assoc a (-a) (-a)]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg b a]

theorem symDiff_subset_nonneg {a b inter : Int} (ha : inter <= a) (hb : inter <= b) :
    0 <= symDiffCard a b inter := by
  unfold symDiffCard
  have h1 := Int.sub_nonneg_of_le ha
  have h2 := Int.sub_nonneg_of_le hb
  have hsum := Int.add_nonneg h1 h2
  have heq : (a - inter) + (b - inter) = (a + b) - 2 * inter := by
    rw [@Int.sub_eq_add_neg a inter, @Int.sub_eq_add_neg b inter]
    rw [Int.add_assoc a (-inter) (b + -inter), Int.add_comm (-inter) (b + -inter)]
    rw [Int.add_assoc b (-inter) (-inter), <- @Int.neg_add inter inter, <- Int.two_mul inter]
    rw [<- Int.add_assoc a b (-(2 * inter)), <- @Int.sub_eq_add_neg (a + b) (2 * inter)]
  rw [heq] at hsum
  exact hsum

theorem union_ge_left {a b inter : Int} (hb : inter <= b) : a <= unionCard a b inter := by
  unfold unionCard
  rw [@Int.sub_eq_add_neg (a + b) inter, Int.add_assoc a b (-inter), <- @Int.sub_eq_add_neg b inter]
  have h1 := Int.add_le_add_left (Int.sub_nonneg_of_le hb) a
  rw [Int.add_zero] at h1
  exact h1

theorem union_ge_right {a b inter : Int} (ha : inter <= a) : b <= unionCard a b inter := by
  rw [unionCard_symm]
  exact union_ge_left ha

theorem adv_miss_gold_diff (a : Int) : symDiffCard a 1 0 = a + 1 :=
  symDiff_disjoint a 1

theorem gold_hit_diff (a : Int) : symDiffCard a 1 1 = a - 1 := by
  unfold symDiffCard
  have h2 : (2 : Int) * 1 = 1 + 1 := rfl
  rw [h2, @Int.sub_eq_add_neg (a + 1) (1 + 1), @Int.neg_add 1 1]
  rw [Int.add_assoc a 1 (-1 + -1), <- Int.add_assoc (1 : Int) (-1) (-1), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg a 1]

theorem gold_singleton_exact : symDiffCard 1 1 1 = 0 :=
  symDiff_identical 1

theorem symDiff_scale (k a b inter : Int) :
    symDiffCard (k * a) (k * b) (k * inter) = k * symDiffCard a b inter := by
  unfold symDiffCard
  rw [<- Int.mul_add k a b, <- Int.mul_assoc 2 k inter, Int.mul_comm 2 k, Int.mul_assoc k 2 inter]
  rw [<- Int.mul_sub k (a + b) (2 * inter)]

theorem union_scale (k a b inter : Int) :
    unionCard (k * a) (k * b) (k * inter) = k * unionCard a b inter := by
  unfold unionCard
  rw [<- Int.mul_add k a b, <- Int.mul_sub k (a + b) inter]

theorem symDiff_eq_union_minus_inter (a b inter : Int) :
    symDiffCard a b inter = unionCard a b inter - inter := by
  rw [<- symDiff_plus_inter_eq_union a b inter, Int.add_sub_cancel]

end SetValuedCounterfactualMetric
