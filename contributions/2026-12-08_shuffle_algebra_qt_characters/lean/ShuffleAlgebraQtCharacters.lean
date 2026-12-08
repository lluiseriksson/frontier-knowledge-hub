namespace ShuffleAlgebraQtCharacters

def reflectInv (a b : Int) : Int × Int := (-a, b)

def shiftRt2 (a b : Int) : Int × Int := (a + 2 * b, b)

def shuffleShift (tau d : Int) : Int := tau - 2 * d

def barDiffSign (k : Int) : Int × Int := (k, -k)

theorem reflect_inv_involutive (a b : Int) :
    reflectInv (reflectInv a b).1 (reflectInv a b).2 = (a, b) := by
  unfold reflectInv
  rw [Int.neg_neg]

theorem axiom3_prime_balance_center (b : Int) :
    reflectInv (-b) b = shiftRt2 (-b) b := by
  unfold reflectInv shiftRt2
  rw [Int.neg_neg]
  have h : -b + 2 * b = b := by
    rw [Int.two_mul, Int.add_comm b b, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
  rw [h]

theorem axiom3_prime_symmetric_pair_lhs (b k : Int) :
    reflectInv (-b - k) b = (b + k, b) := by
  unfold reflectInv
  have h : -(-b - k) = b + k := by
    rw [@Int.sub_eq_add_neg (-b) k, Int.neg_add, Int.neg_neg, Int.neg_neg]
  rw [h]

theorem axiom3_prime_symmetric_pair_rhs (b k : Int) :
    shiftRt2 (-b + k) b = (b + k, b) := by
  unfold shiftRt2
  have h : -b + k + 2 * b = b + k := by
    rw [Int.two_mul, Int.add_assoc (-b) k (b + b), Int.add_comm k (b + b)]
    rw [← Int.add_assoc (-b) (b + b) k]
    rw [← Int.add_assoc (-b) b b, Int.add_left_neg b, Int.zero_add]
  rw [h]

theorem axiom3_prime_pair_match (b k : Int) :
    reflectInv (-b - k) b = shiftRt2 (-b + k) b := by
  rw [axiom3_prime_symmetric_pair_lhs, axiom3_prime_symmetric_pair_rhs]

theorem shuffle_shift_zero_deg (tau : Int) :
    shuffleShift tau 0 = tau := by
  unfold shuffleShift
  rw [Int.mul_zero, Int.sub_zero]

theorem shuffle_shift_additive (t1 d1 t2 d2 : Int) :
    shuffleShift (t1 + t2) (d1 + d2) = shuffleShift t1 d1 + shuffleShift t2 d2 := by
  unfold shuffleShift
  rw [Int.mul_add, @Int.sub_eq_add_neg (t1 + t2) (2 * d1 + 2 * d2)]
  rw [@Int.sub_eq_add_neg t1 (2 * d1), @Int.sub_eq_add_neg t2 (2 * d2)]
  rw [Int.neg_add]
  rw [Int.add_assoc t1 t2 (-(2 * d1) + -(2 * d2))]
  rw [Int.add_left_comm t2 (-(2 * d1)) (-(2 * d2))]
  rw [← Int.add_assoc t1 (-(2 * d1)) (t2 + -(2 * d2))]

theorem shuffle_shift_nonneg (tau d : Int) (h : 2 * d ≤ tau) :
    0 ≤ shuffleShift tau d := by
  unfold shuffleShift
  exact Int.sub_nonneg.mpr h

theorem shuffle_shift_monotone_tau (t1 t2 d : Int) (h : t1 ≤ t2) :
    shuffleShift t1 d ≤ shuffleShift t2 d := by
  unfold shuffleShift
  exact Int.sub_le_sub_right h (2 * d)

theorem strict_neg_pos_disjoint (dt : Int) (h : dt < 0) : 0 < -dt := by
  exact Int.neg_pos.mpr h

theorem strict_neg_ne_positive_flip (d1 d2 : Int) (h1 : d1 < 0) (h2 : d2 < 0) :
    d1 ≠ -d2 := by
  intro heq
  have hp : 0 < -d2 := Int.neg_pos.mpr h2
  rw [← heq] at hp
  exact Int.lt_irrefl 0 (Int.lt_trans hp h1)

theorem bar_cancellation_unique_term (c1 c2 : Int) (h : c1 = c2) :
    c1 - (-c1) = c2 - (-c2) := by
  rw [h]

theorem bar_anti_involution_neg (c : Int) :
    -c - (-(-c)) = -(c - (-c)) := by
  rw [Int.neg_neg, @Int.sub_eq_add_neg (-c) c, @Int.sub_eq_add_neg c (-c), Int.neg_neg]
  rw [Int.neg_add]

theorem r_degree_preserved_reflect (a b : Int) :
    (reflectInv a b).2 = b := by rfl

theorem r_degree_preserved_shift (a b : Int) :
    (shiftRt2 a b).2 = b := by rfl

theorem specialization_t1_sum_eval (c1 c2 : Int) :
    c1 * 1 + c2 * 1 = c1 + c2 := by
  rw [Int.mul_one, Int.mul_one]

theorem specialization_t1_mul_compat (a1 a2 b1 b2 : Int) :
    (a1 + a2) * (b1 + b2) = a1 * b1 + a1 * b2 + a2 * b1 + a2 * b2 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  rw [← Int.add_assoc (a1 * b1 + a1 * b2) (a2 * b1) (a2 * b2)]

theorem vanishing_filtration_drop_nonneg (k : Nat) : 0 ≤ 2 * k := by
  exact Nat.zero_le (2 * k)

theorem double_pole_shift_even (d : Int) : (2 * d) + (- (2 * d)) = 0 := by
  exact Int.add_right_neg (2 * d)

theorem center_balance_step_zero (b : Int) : b + (-b) = 0 := by
  exact Int.add_right_neg b

end ShuffleAlgebraQtCharacters
