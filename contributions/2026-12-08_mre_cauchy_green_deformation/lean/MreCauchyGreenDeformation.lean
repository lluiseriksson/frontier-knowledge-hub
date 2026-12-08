/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11261
  Afshari, Sethi, Barber & Ponnusami — Finite-Strain Cauchy-Green C = F^T F
  (20 theorems, Init-only).
-/

namespace MreCauchyGreenDeformation

def c11 (a c : Int) : Int := a * a + c * c

def c12 (a b c d : Int) : Int := a * b + c * d

def c22 (b d : Int) : Int := b * b + d * d

def traceC (a b c d : Int) : Int := c11 a c + c22 b d

def detF (a b c d : Int) : Int := a * d - b * c

def detC (a b c d : Int) : Int := c11 a c * c22 b d - c12 a b c d * c12 a b c d

theorem mre_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem mre_swap23 (p q r s : Int) : (p + q) + (r + s) = (p + r) + (q + s) := by
  rw [Int.add_assoc p q (r + s), <- Int.add_assoc q r s, Int.add_comm q r]
  rw [Int.add_assoc r q s, <- Int.add_assoc p r (q + s)]

theorem mre_cancel_neg (C A D B M : Int) :
    ((C + A) + (D + B)) - (C + M + (M + B)) = A + -M + (-M + D) := by
  have h1 : (C + A) + (D + B) = ((A + -M) + (-M + D)) + (C + M + (M + B)) := by
    rw [Int.add_comm (-M) D, mre_swap23 A (-M) D (-M)]
    rw [Int.add_comm M B, mre_swap23 C M B M]
    rw [mre_swap23 (A + D) (-M + -M) (C + B) (M + M)]
    have hz : (-M + -M) + (M + M) = 0 := by
      rw [mre_swap23 (-M) (-M) M M, Int.add_left_neg, Int.zero_add]
    rw [hz, Int.add_zero, mre_swap23 A D C B, Int.add_comm A C]
  rw [h1, Int.add_sub_cancel]

theorem detC_eq_detF_sq (a b c d : Int) : detC a b c d = detF a b c d * detF a b c d := by
  unfold detC c11 c12 c22 detF
  rw [Int.add_mul (a * a) (c * c) (b * b + d * d)]
  rw [Int.mul_add (a * a) (b * b) (d * d), Int.mul_add (c * c) (b * b) (d * d)]
  rw [Int.add_mul (a * b) (c * d) (a * b + c * d)]
  rw [Int.mul_add (a * b) (a * b) (c * d), Int.mul_add (c * d) (a * b) (c * d)]
  rw [@Int.sub_eq_add_neg (a * d) (b * c)]
  rw [Int.add_mul (a * d) (-(b * c)) (a * d + -(b * c))]
  rw [Int.mul_add (a * d) (a * d) (-(b * c)), Int.mul_add (-(b * c)) (a * d) (-(b * c))]
  have ha1 : (a * a) * (d * d) = (a * d) * (a * d) := by
    rw [Int.mul_assoc a a (d * d), <- Int.mul_assoc a d d, Int.mul_comm (a * d) d, <- Int.mul_assoc a d (a * d)]
  have ha2 : (c * c) * (b * b) = (b * c) * (b * c) := by
    rw [Int.mul_comm (c * c) (b * b)]
    rw [Int.mul_assoc b b (c * c), <- Int.mul_assoc b c c, Int.mul_comm (b * c) c, <- Int.mul_assoc b c (b * c)]
  have ha3 : (a * a) * (b * b) = (a * b) * (a * b) := by
    rw [Int.mul_assoc a a (b * b), <- Int.mul_assoc a b b, Int.mul_comm (a * b) b, <- Int.mul_assoc a b (a * b)]
  have ha4 : (c * c) * (d * d) = (c * d) * (c * d) := by
    rw [Int.mul_assoc c c (d * d), <- Int.mul_assoc c d d, Int.mul_comm (c * d) d, <- Int.mul_assoc c d (c * d)]
  have hc1 : (a * b) * (c * d) = ((a * b) * c) * d := (Int.mul_assoc (a * b) c d).symm
  have hc2 : (c * d) * (a * b) = ((a * b) * c) * d := by
    rw [Int.mul_comm (c * d) (a * b)]
    exact hc1
  have hn1 : (a * d) * (-(b * c)) = -(((a * b) * c) * d) := by
    rw [Int.mul_neg (a * d) (b * c), <- Int.mul_assoc (a * d) b c]
    rw [Int.mul_assoc a d b, Int.mul_comm d b, <- Int.mul_assoc a b d]
    rw [Int.mul_assoc (a * b) d c, Int.mul_comm d c, <- Int.mul_assoc (a * b) c d]
  have hn2 : (-(b * c)) * (a * d) = -(((a * b) * c) * d) := by
    rw [Int.neg_mul (b * c) (a * d), Int.mul_comm (b * c) (a * d)]
    rw [<- Int.mul_assoc (a * d) b c, Int.mul_assoc a d b, Int.mul_comm d b]
    rw [<- Int.mul_assoc a b d, Int.mul_assoc (a * b) d c, Int.mul_comm d c, <- Int.mul_assoc (a * b) c d]
  have hn3 : (-(b * c)) * (-(b * c)) = (b * c) * (b * c) := Int.neg_mul_neg (b * c) (b * c)
  rw [ha1, ha2, ha3, ha4, hc1, hc2, hn1, hn2, hn3]
  exact mre_cancel_neg ((a * b) * (a * b)) ((a * d) * (a * d)) ((b * c) * (b * c)) ((c * d) * (c * d)) (((a * b) * c) * d)

theorem detC_nonneg (a b c d : Int) : 0 <= detC a b c d := by
  rw [detC_eq_detF_sq]
  exact mre_sq_nonneg (detF a b c d)

theorem detC_pos {a b c d : Int} (h : 0 < detF a b c d) : 0 < detC a b c d := by
  rw [detC_eq_detF_sq]
  exact Int.mul_pos h h

theorem c11_nonneg (a c : Int) : 0 <= c11 a c :=
  Int.add_nonneg (mre_sq_nonneg a) (mre_sq_nonneg c)

theorem c22_nonneg (b d : Int) : 0 <= c22 b d :=
  Int.add_nonneg (mre_sq_nonneg b) (mre_sq_nonneg d)

theorem traceC_nonneg (a b c d : Int) : 0 <= traceC a b c d :=
  Int.add_nonneg (c11_nonneg a c) (c22_nonneg b d)

theorem c12_sq_le_diag_prod (a b c d : Int) :
    c12 a b c d * c12 a b c d <= c11 a c * c22 b d :=
  Int.le_of_sub_nonneg (detC_nonneg a b c d)

theorem traceC_ge_c11 (a b c d : Int) : c11 a c <= traceC a b c d :=
  Int.le_add_of_nonneg_right (c22_nonneg b d)

theorem traceC_ge_c22 (a b c d : Int) : c22 b d <= traceC a b c d :=
  Int.le_add_of_nonneg_left (c11_nonneg a c)

theorem traceC_rigid_rot (u v : Int) : traceC u (-v) v u = 2 * (u * u + v * v) := by
  unfold traceC c11 c22
  rw [Int.neg_mul_neg v v, Int.add_comm (v * v) (u * u), <- Int.two_mul (u * u + v * v)]

theorem detC_identity_frame : detC 1 0 0 1 = 1 := rfl

theorem traceC_identity_frame : traceC 1 0 0 1 = 2 := rfl

theorem c12_ortho (a b c d : Int) (h : c12 a b c d = 0) :
    detC a b c d = c11 a c * c22 b d := by
  unfold detC
  rw [h, Int.mul_zero, Int.sub_zero]

theorem detF_identity_frame : detF 1 0 0 1 = 1 := rfl

theorem c11_even (a c : Int) : c11 (-a) (-c) = c11 a c := by
  unfold c11
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem c22_even (b d : Int) : c22 (-b) (-d) = c22 b d := by
  unfold c22
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem detC_sample : detC 2 1 0 3 = 36 := rfl

end MreCauchyGreenDeformation
