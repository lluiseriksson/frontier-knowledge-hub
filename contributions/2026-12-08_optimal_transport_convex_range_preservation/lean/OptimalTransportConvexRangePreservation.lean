/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11624
  Tiantian Yang — Interpretable Multimodal Data Fusion via OT Alignment
  (20 theorems, Init-only).
-/

namespace OptimalTransportConvexRangePreservation

def conv3 (w1 w2 w3 x1 x2 x3 : Int) : Int :=
  w1 * x1 + w2 * x2 + w3 * x3

def mass3 (w1 w2 w3 : Int) : Int := w1 + w2 + w3

def rangeSpan (lo hi : Int) : Int := hi - lo

theorem mass3_nonneg {w1 w2 w3 : Int} (h1 : 0 <= w1) (h2 : 0 <= w2) (h3 : 0 <= w3) :
    0 <= mass3 w1 w2 w3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem conv3_constant (w1 w2 w3 c : Int) :
    conv3 w1 w2 w3 c c c = mass3 w1 w2 w3 * c := by
  unfold conv3 mass3
  rw [Int.add_mul (w1 + w2) w3 c, Int.add_mul w1 w2 c]

theorem conv3_zero_weights (x1 x2 x3 : Int) :
    conv3 0 0 0 x1 x2 x3 = 0 := by
  unfold conv3
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem conv3_lower {w1 w2 w3 x1 x2 x3 lo : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (hx1 : lo <= x1) (hx2 : lo <= x2) (hx3 : lo <= x3) :
    mass3 w1 w2 w3 * lo <= conv3 w1 w2 w3 x1 x2 x3 := by
  rw [<- conv3_constant w1 w2 w3 lo]
  unfold conv3
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx1 hw1) (Int.mul_le_mul_of_nonneg_left hx2 hw2))
    (Int.mul_le_mul_of_nonneg_left hx3 hw3)

theorem conv3_upper {w1 w2 w3 x1 x2 x3 hi : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hw3 : 0 <= w3)
    (hx1 : x1 <= hi) (hx2 : x2 <= hi) (hx3 : x3 <= hi) :
    conv3 w1 w2 w3 x1 x2 x3 <= mass3 w1 w2 w3 * hi := by
  rw [<- conv3_constant w1 w2 w3 hi]
  unfold conv3
  exact Int.add_le_add
    (Int.add_le_add (Int.mul_le_mul_of_nonneg_left hx1 hw1) (Int.mul_le_mul_of_nonneg_left hx2 hw2))
    (Int.mul_le_mul_of_nonneg_left hx3 hw3)

theorem conv3_e1 (x1 x2 x3 : Int) : conv3 1 0 0 x1 x2 x3 = x1 := by
  unfold conv3
  rw [Int.one_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem conv3_e2 (x1 x2 x3 : Int) : conv3 0 1 0 x1 x2 x3 = x2 := by
  unfold conv3
  rw [Int.zero_mul, Int.one_mul, Int.zero_mul, Int.zero_add, Int.add_zero]

theorem conv3_e3 (x1 x2 x3 : Int) : conv3 0 0 1 x1 x2 x3 = x3 := by
  unfold conv3
  rw [Int.zero_mul, Int.zero_mul, Int.one_mul, Int.zero_add, Int.zero_add]

theorem conv3_mono_x1 {w1 w2 w3 x1a x1b x2 x3 : Int} (hw1 : 0 <= w1) (h : x1a <= x1b) :
    conv3 w1 w2 w3 x1a x2 x3 <= conv3 w1 w2 w3 x1b x2 x3 := by
  unfold conv3
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h hw1) _) _

theorem conv3_mono_x3 {w1 w2 w3 x1 x2 x3a x3b : Int} (hw3 : 0 <= w3) (h : x3a <= x3b) :
    conv3 w1 w2 w3 x1 x2 x3a <= conv3 w1 w2 w3 x1 x2 x3b := by
  unfold conv3
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h hw3) _

theorem conv3_scale_x (w1 w2 w3 x1 x2 x3 c : Int) :
    conv3 w1 w2 w3 (c * x1) (c * x2) (c * x3) = c * conv3 w1 w2 w3 x1 x2 x3 := by
  unfold conv3
  rw [Int.mul_add c (w1 * x1 + w2 * x2) (w3 * x3), Int.mul_add c (w1 * x1) (w2 * x2)]
  rw [<- Int.mul_assoc c w1 x1, Int.mul_comm c w1, Int.mul_assoc w1 c x1]
  rw [<- Int.mul_assoc c w2 x2, Int.mul_comm c w2, Int.mul_assoc w2 c x2]
  rw [<- Int.mul_assoc c w3 x3, Int.mul_comm c w3, Int.mul_assoc w3 c x3]

theorem ot_mean_preserve_2x3 (x1 x2 x3 : Int) :
    conv3 2 1 0 x1 x2 x3 + conv3 0 1 2 x1 x2 x3 = 2 * (x1 + x2 + x3) := by
  unfold conv3
  rw [Int.zero_mul, Int.add_zero, Int.zero_mul, Int.zero_add, Int.one_mul]
  rw [Int.add_assoc (2 * x1) x2 (x2 + 2 * x3), <- Int.add_assoc x2 x2 (2 * x3)]
  rw [<- Int.two_mul x2, <- Int.mul_add 2 x2 x3, <- Int.mul_add 2 x1 (x2 + x3), <- Int.add_assoc x1 x2 x3]

theorem rangeSpan_nonneg {lo hi : Int} (h : lo <= hi) : 0 <= rangeSpan lo hi :=
  Int.sub_nonneg_of_le h

theorem rangeSpan_zero (x : Int) : rangeSpan x x = 0 := Int.sub_self x

theorem rangeSpan_mono_hi {lo h1 h2 : Int} (h : h1 <= h2) :
    rangeSpan lo h1 <= rangeSpan lo h2 :=
  Int.sub_le_sub_right h lo

theorem rangeSpan_anti_lo {l1 l2 hi : Int} (h : l1 <= l2) :
    rangeSpan l2 hi <= rangeSpan l1 hi :=
  Int.sub_le_sub_left h hi

theorem mass3_unit_simplex : mass3 2 1 0 = 3 := rfl

theorem conv3_sample_lo : conv3 2 1 0 (-1) 3 8 = 1 := rfl

theorem conv3_sample_const : conv3 1 1 1 5 5 5 = 15 := rfl

theorem rangeSpan_sample : rangeSpan (-2) 7 = 9 := rfl

end OptimalTransportConvexRangePreservation
