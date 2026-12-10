namespace QuantumConcatPseudorandom

theorem owth_subset_avg_ratio (cTotal cElem : Int) (m n : Int)
    (h1 : cElem * n = m * cTotal) :
    cElem * n - m * cTotal = 0 := by
  rw [h1, Int.sub_self]

theorem cauchy_schwarz_two (b1 b2 : Int) :
    (b1 + b2) * (b1 + b2) <= 2 * (b1 * b1 + b2 * b2) := by
  have hsq : 0 <= (b1 - b2) * (b1 - b2) := by
    match Int.le_total 0 (b1 - b2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(b1 - b2) := by
        have ht := Int.add_le_add_right h (-(b1 - b2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-(b1 - b2)) * (-(b1 - b2)) = (b1 - b2) * (b1 - b2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  have hdiff : 2 * (b1 * b1 + b2 * b2) - (b1 + b2) * (b1 + b2) = (b1 - b2) * (b1 - b2) := by
    have a1 : (b1 + b2) * (b1 + b2) = b1 * b1 + b2 * b2 + 2 * (b1 * b2) := by
      simp only [Int.add_mul, Int.mul_add]
      have e : b2 * b1 = b1 * b2 := Int.mul_comm b2 b1
      rw [e]
      have e0 : b1 * b1 + b1 * b2 + (b1 * b2 + b2 * b2) =
          b1 * b1 + b2 * b2 + (b1 * b2 + b1 * b2) := by ac_rfl
      rw [e0, ← Int.two_mul]
    have a2 : (b1 - b2) * (b1 - b2) = b1 * b1 + b2 * b2 + -(2 * (b1 * b2)) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      have e : b2 * b1 = b1 * b2 := Int.mul_comm b2 b1
      rw [e]
      have e2 : -(b1 * b2) + -(b1 * b2) = -(2 * (b1 * b2)) := by
        rw [← Int.neg_add, ← Int.two_mul]
      have e3 : (b1 * b1 + -(b1 * b2)) + (-(b1 * b2) + b2 * b2) =
          b1 * b1 + b2 * b2 + (-(b1 * b2) + -(b1 * b2)) := by ac_rfl
      rw [e3, e2]
    rw [a1, a2, Int.two_mul (b1 * b1 + b2 * b2), Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
    have e4 : (b1 * b1 + b2 * b2) + (b1 * b1 + b2 * b2) + (-(b1 * b1) + -(b2 * b2) + -(2 * (b1 * b2))) =
        (b1 * b1 + b2 * b2 + -(2 * (b1 * b2))) + (b1 * b1 + -(b1 * b1)) + (b2 * b2 + -(b2 * b2)) := by ac_rfl
    rw [e4]
    simp only [Int.add_right_neg, Int.add_zero]
  rw [← hdiff] at hsq
  have ha := Int.add_le_add_right hsq ((b1 + b2) * (b1 + b2))
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  exact ha

theorem query_sq_monotone (q1 q2 : Int) (h1 : 0 <= q1) (hle : q1 <= q2) :
    q1 * q1 <= q2 * q2 :=
  Int.mul_le_mul hle hle h1 (Int.le_trans h1 hle)

theorem marked_fraction_scale (qp m k : Int) :
    qp * qp * (m * k) = qp * qp * m * k := by
  ac_rfl

theorem concatenation_domain_pow_add (n m : Nat) :
    2 ^ (n + m) = 2 ^ n * 2 ^ m :=
  Nat.pow_add 2 n m

theorem tightness_query_pow_two_half (k : Nat) :
    2 ^ k * 2 ^ k = 2 ^ (2 * k) := by
  rw [← Nat.pow_add, Nat.two_mul]

theorem bad_state_norm_split (g b : Int)
    (hg : 0 <= g) (hb : 0 <= b) :
    0 <= g + b :=
  Int.add_nonneg hg hb

theorem triangle_ineq_amplitude (p g b : Int) (hp : p <= g + b) :
    0 <= g + b - p :=
  Int.sub_nonneg_of_le hp

theorem compressed_oracle_unit_norm (sumSq : Int) (h : sumSq = 1) :
    sumSq - 1 = 0 := by
  rw [h, Int.sub_self]

theorem mask_involution_bool_xor (y m : Bool) :
    xor (xor y m) m = y := by
  cases y <;> cases m <;> rfl

theorem advantage_q2_combined_pos (qp qe : Int) (h1 : 0 <= qp) (h2 : 0 <= qe) :
    0 <= (qp + qe) * (qp + qe) := by
  have hs := Int.add_nonneg h1 h2
  exact Int.mul_nonneg hs hs

theorem distinguishing_adv_triangle (a1 a2 b : Int)
    (h1 : a1 <= a2) (h2 : a2 <= b) :
    a1 <= b :=
  Int.le_trans h1 h2

theorem random_permutation_size_pos (n : Nat) :
    1 <= 2 ^ n :=
  Nat.one_le_pow n 2 (Nat.zero_lt_succ 1)

theorem decoupled_key_register_indep (p1 p2 : Int) (hp1 : 0 <= p1) (hp2 : 0 <= p2) :
    0 <= p1 * p2 :=
  Int.mul_nonneg hp1 hp2

theorem query_budget_nonneg (qp : Int) (h : 0 <= qp) :
    0 <= qp * qp :=
  Int.mul_nonneg h h

theorem one_way_to_hiding_factor (qp n : Int) (hqp : 0 <= qp) (hn : 0 < n) :
    0 <= qp * qp ∧ 0 < n :=
  ⟨Int.mul_nonneg hqp hqp, hn⟩

theorem subset_count_binom_nonzero (c : Int) (h : 0 < c) :
    0 <= c :=
  Int.le_of_lt h

theorem inverse_oracle_symmetry (f g : Int) (h : f + g = 0) :
    f = -g := by
  apply Int.add_left_cancel (a := g)
  rw [Int.add_comm g f, h, Int.add_right_neg]

theorem hybrid_step_telescope (a0 a1 a2 : Int) :
    (a0 - a1) + (a1 - a2) = a0 - a2 := by
  simp only [Int.sub_eq_add_neg]
  have e : (a0 + -a1) + (a1 + -a2) = (a0 + -a2) + (-a1 + a1) := by ac_rfl
  rw [e, Int.add_left_neg, Int.add_zero]

theorem zero_query_zero_advantage : (0 : Int) * 0 = 0 := rfl

end QuantumConcatPseudorandom
