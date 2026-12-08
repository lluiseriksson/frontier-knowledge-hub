namespace Gpt2LayerNormExtraction

/-- Scaled orthogonal centering component `(d * x - s)` avoiding division by `d`. -/
def centeredCoord (d x sumAll : Int) : Int := d * x - sumAll

/-- Tangent projection rank after quotienting shift and radial modes `(d - 2)`. -/
def tangentRank (d : Nat) : Nat := d - 2

theorem centeredCoord_shift_invariant (d x sumAll c : Int) :
    centeredCoord d (x + c) (sumAll + d * c) = centeredCoord d x sumAll := by
  dsimp [centeredCoord]
  rw [Int.mul_add d x c, Int.sub_eq_add_neg (a := d * x + d * c) (b := sumAll + d * c)]
  rw [Int.neg_add (a := sumAll) (b := d * c)]
  rw [Int.add_assoc (d * x) (d * c) (-sumAll + -(d * c))]
  rw [Int.add_comm (-sumAll) (-(d * c)), ← Int.add_assoc (d * c) (-(d * c)) (-sumAll)]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := d * x) (b := sumAll)]

theorem centeredCoord_uniform_zero (d c : Int) :
    centeredCoord d c (d * c) = 0 := by
  dsimp [centeredCoord]
  exact Int.sub_self (d * c)

theorem centeredCoord_scale (d x sumAll k : Int) :
    centeredCoord d (k * x) (k * sumAll) = k * centeredCoord d x sumAll := by
  dsimp [centeredCoord]
  rw [Int.mul_comm d (k * x), Int.mul_assoc k x d, Int.mul_comm x d]
  rw [← Int.mul_sub k (d * x) sumAll]

theorem centeredCoord_add (d x1 x2 s1 s2 : Int) :
    centeredCoord d (x1 + x2) (s1 + s2) = centeredCoord d x1 s1 + centeredCoord d x2 s2 := by
  dsimp [centeredCoord]
  rw [Int.mul_add d x1 x2]
  rw [Int.sub_eq_add_neg (a := d * x1 + d * x2) (b := s1 + s2), Int.neg_add (a := s1) (b := s2)]
  rw [Int.sub_eq_add_neg (a := d * x1) (b := s1), Int.sub_eq_add_neg (a := d * x2) (b := s2)]
  rw [Int.add_assoc (d * x1) (d * x2) (-s1 + -s2), Int.add_comm (d * x2) (-s1 + -s2)]
  rw [Int.add_assoc (-s1) (-s2) (d * x2), Int.add_comm (-s2) (d * x2)]
  rw [← Int.add_assoc (d * x1) (-s1) (d * x2 + -s2)]

theorem centeredCoord_neg (d x sumAll : Int) :
    centeredCoord d (-x) (-sumAll) = -centeredCoord d x sumAll := by
  dsimp [centeredCoord]
  rw [Int.mul_neg d x]
  rw [Int.sub_eq_add_neg (a := -(d * x)) (b := -sumAll)]
  rw [Int.sub_eq_add_neg (a := d * x) (b := sumAll), Int.neg_add (a := d * x) (b := -sumAll)]

theorem centered_two_sum_zero (x1 x2 : Int) :
    centeredCoord 2 x1 (x1 + x2) + centeredCoord 2 x2 (x1 + x2) = 0 := by
  dsimp [centeredCoord]
  rw [Int.two_mul x1, Int.two_mul x2]
  rw [Int.sub_eq_add_neg (a := x1 + x1) (b := x1 + x2), Int.neg_add (a := x1) (b := x2)]
  rw [Int.add_assoc x1 x1 (-x1 + -x2), ← Int.add_assoc x1 (-x1) (-x2), Int.add_right_neg, Int.zero_add]
  rw [Int.sub_eq_add_neg (a := x2 + x2) (b := x1 + x2), Int.neg_add (a := x1) (b := x2)]
  rw [Int.add_comm (-x1) (-x2), Int.add_assoc x2 x2 (-x2 + -x1)]
  rw [← Int.add_assoc x2 (-x2) (-x1), Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (x1 + -x2) x2 (-x1), Int.add_assoc x1 (-x2) x2, Int.add_left_neg, Int.add_zero]
  exact Int.add_right_neg x1

theorem centered_idempotent_on_zero_sum (d x : Int) :
    centeredCoord d x 0 = d * x := by
  dsimp [centeredCoord]
  rw [Int.sub_zero]

theorem tangentRank_add_two {d : Nat} (hd : 2 <= d) : tangentRank d + 2 = d := by
  dsimp [tangentRank]
  exact Nat.sub_add_cancel hd

theorem tangentRank_le_centerRank (d : Nat) : tangentRank d <= d - 1 := by
  dsimp [tangentRank]
  exact Nat.sub_le_sub_left (by decide : 1 <= 2) d

theorem tangentRank_lt_dim {d : Nat} (hd : 2 <= d) : tangentRank d < d := by
  dsimp [tangentRank]
  exact Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) hd) (by decide : 0 < 2)

theorem tangentRank_nonneg (d : Nat) : 0 <= tangentRank d :=
  Nat.zero_le (d - 2)

theorem radial_annihilation_scaled (uSq uDot : Int) :
    uSq * uDot - uDot * uSq = 0 := by
  rw [Int.mul_comm uDot uSq, Int.sub_self]

theorem tangent_norm_contraction (rNorm uDotSq : Int) (h : uDotSq <= rNorm) :
    0 <= rNorm - uDotSq := Int.sub_nonneg.mpr h

theorem canonical_bias_shift (ab b : Int) : ab + b = b + ab := Int.add_comm ab b

theorem canonical_attn_bilinear_scale (k q v : Int) :
    (k * q) * v = q * (k * v) := by
  rw [Int.mul_comm k q, Int.mul_assoc q k v]

theorem hessian_symmetry_cross (a b c : Int) :
    (a * b) * c = a * (b * c) := Int.mul_assoc a b c

theorem residual_norm_sq_nonneg (a b : Int) : 0 <= (a - b) * (a - b) := by
  cases Int.le_total 0 (a - b) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -(a - b) := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem mlp_hidden_dim_monotone {d1 d2 : Nat} (h : d1 <= d2) :
    4 * d1 <= 4 * d2 := Nat.mul_le_mul_left 4 h

theorem flattening_scale_pos {lam : Nat} (h : 1 <= lam) : 0 < lam * lam :=
  Nat.mul_pos h h

theorem extraction_layer_count_pos {L : Nat} (h : 1 <= L) : 0 < L := h

end Gpt2LayerNormExtraction
