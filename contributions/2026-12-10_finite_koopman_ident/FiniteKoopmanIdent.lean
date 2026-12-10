namespace FiniteKoopmanIdent

theorem interval_second_moment_cleared (b a : Int) :
    ((2 * b + 2 * a - 1) * (2 * b + 2 * a - 1) * (2 * b + 2 * a - 1) -
     (2 * b - 1) * (2 * b - 1) * (2 * b - 1)) =
      2 * a * (a * a + 3 * (2 * b + a - 1) * (2 * b + a - 1)) := by
  -- Use symmetry around centered u = 2*b + a - 1: hi = u + a, lo = u - a
  have hdiff : ∀ u : Int, (u + a) * (u + a) * (u + a) - (u - a) * (u - a) * (u - a) =
      2 * a * (a * a + 3 * u * u) := by
    intro u
    have e1 : (u + a) * (u + a) * (u + a) = u * u * u + 3 * u * u * a + 3 * u * a * a + a * a * a := by
      simp only [Int.add_mul, Int.mul_add]
      have c1 : u * a * u = u * u * a := by ac_rfl
      have c2 : a * u * u = u * u * a := by ac_rfl
      have h3t : ∀ t : Int, t + t + t = 3 * t := by
        intro t
        have e : (3 : Int) * t = t + (t + t) := by
          rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul, Int.two_mul]
        rw [e]
        ac_rfl
      have c3 : u * u * a + u * u * a + u * u * a = 3 * u * u * a := by
        rw [h3t (u * u * a)]
        ac_rfl
      have c4 : a * u * a = u * a * a := by ac_rfl
      have c5 : a * a * u = u * a * a := by ac_rfl
      have c6 : u * a * a + u * a * a + u * a * a = 3 * u * a * a := by
        rw [h3t (u * a * a)]
        ac_rfl
      rw [c1, c2, c4, c5]
      have all : u * u * u + u * u * a + (u * u * a + u * a * a) + (u * u * a + u * a * a + (u * a * a + a * a * a)) =
          u * u * u + (u * u * a + u * u * a + u * u * a) + (u * a * a + u * a * a + u * a * a) + a * a * a := by ac_rfl
      rw [all, c3, c6]
    have e2 : (u - a) * (u - a) * (u - a) = u * u * u + -(3 * u * u * a) + 3 * u * a * a + -(a * a * a) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      have c1 : u * a * u = u * u * a := by ac_rfl
      have c2 : a * u * u = u * u * a := by ac_rfl
      have c4 : a * u * a = u * a * a := by ac_rfl
      have c5 : a * a * u = u * a * a := by ac_rfl
      rw [c1, c2, c4, c5]
      have h3t : ∀ t : Int, t + t + t = 3 * t := by
        intro t
        have e : (3 : Int) * t = t + (t + t) := by
          rw [show (3 : Int) = 1 + 2 by rfl, Int.add_mul, Int.one_mul, Int.two_mul]
        rw [e]
        ac_rfl
      have c3 : -(u * u * a) + -(u * u * a) + -(u * u * a) = -(3 * u * u * a) := by
        rw [← Int.neg_add, ← Int.neg_add, h3t (u * u * a)]
        ac_rfl
      have c6 : u * a * a + u * a * a + u * a * a = 3 * u * a * a := by
        rw [h3t (u * a * a)]
        ac_rfl
      have all : (u * u * u + -(u * u * a) + (-(u * u * a) + u * a * a)) +
          (-(u * u * a) + u * a * a + (u * a * a + -(a * a * a))) =
          u * u * u + (-(u * u * a) + -(u * u * a) + -(u * u * a)) +
          (u * a * a + u * a * a + u * a * a) + -(a * a * a) := by ac_rfl
      rw [all, c3, c6]
    rw [e1, e2]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have comb : u * u * u + 3 * u * u * a + 3 * u * a * a + a * a * a +
        (-(u * u * u) + 3 * u * u * a + -(3 * u * a * a) + a * a * a) =
        (a * a * a + a * a * a) + (3 * u * u * a + 3 * u * u * a) +
        (u * u * u + -(u * u * u)) + (3 * u * a * a + -(3 * u * a * a)) := by ac_rfl
    rw [comb, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    rw [Int.mul_add]
    have r1 : 2 * a * (a * a) = a * a * a + a * a * a := by
      rw [Int.two_mul, Int.add_mul]
      ac_rfl
    have r2 : 2 * a * (3 * u * u) = 3 * u * u * a + 3 * u * u * a := by
      rw [Int.two_mul, Int.add_mul]
      ac_rfl
    rw [r1, r2]
  have hs := hdiff (2 * b + a - 1)
  have hu1 : (2 * b + a - 1) + a = 2 * b + 2 * a - 1 := by
    simp only [Int.sub_eq_add_neg, Int.two_mul]
    ac_rfl
  have hu2 : (2 * b + a - 1) - a = 2 * b - 1 := by
    simp only [Int.sub_eq_add_neg]
    have e : 2 * b + a + -1 + -a = (2 * b + -1) + (a + -a) := by ac_rfl
    rw [e, Int.add_right_neg, Int.add_zero]
  rw [hu1, hu2] at hs
  exact hs

theorem koopman_subspace_monotone (dV dW : Int) (h : dV <= dW) :
    0 <= dW - dV :=
  Int.sub_nonneg_of_le h

theorem convex_trace_linearity_two (p1 p2 t1 t2 : Int) :
    p1 * t1 + p2 * t2 = p2 * t2 + p1 * t1 :=
  Int.add_comm (p1 * t1) (p2 * t2)

theorem probability_simplex_two (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem polarization_real_symmetric (u v : Int) :
    u + v = v + u :=
  Int.add_comm u v

theorem polarization_imag_skew (u v : Int) :
    (u - v) + (v - u) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : (u + -v) + (v + -u) = (u + -u) + (-v + v) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem peripheral_eigval_unit_norm (c s : Int) (h : c * c + s * s = 1) :
    0 <= c * c + s * s := by
  rw [h]
  exact Int.le.intro 1 rfl

theorem invariant_dim_lower_bound (k : Int) (h : 2 <= k) :
    1 < k :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (1 : Int) < 2) h

theorem product_entropy_additivity (hZ hR : Int) (hz : hZ = 0) :
    hZ + hR = hR := by
  rw [hz, Int.zero_add]

theorem finite_record_galerkin_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem piecewise_partition_measure (a1 a2 a3 : Int)
    (h1 : 0 <= a1) (h2 : 0 <= a2) (h3 : 0 <= a3) :
    0 <= a1 + a2 + a3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem midpoint_variance_nonneg (a m : Int) (ha : 0 <= a) :
    0 <= a * a * a + 3 * a * (2 * m - 1) * (2 * m - 1) := by
  have ha3 : 0 <= a * a * a := Int.mul_nonneg (Int.mul_nonneg ha ha) ha
  have h3a : 0 <= 3 * a := Int.mul_nonneg (Int.le.intro 3 rfl) ha
  have hs := finite_record_galerkin_nonneg (2 * m - 1)
  have ht : 0 <= 3 * a * (2 * m - 1) * (2 * m - 1) := by
    have e : 3 * a * (2 * m - 1) * (2 * m - 1) = (3 * a) * ((2 * m - 1) * (2 * m - 1)) := by ac_rfl
    rw [e]
    exact Int.mul_nonneg h3a hs
  exact Int.add_nonneg ha3 ht

theorem weak_mixing_blocks_all_nontrivial (m1 mTot : Int) (h : m1 < mTot) :
    0 < mTot - m1 :=
  Int.sub_pos_of_lt h

theorem galerkin_inner_product_add (a b c : Int) :
    (a + b) * c = a * c + b * c :=
  Int.add_mul a b c

theorem measure_preserving_norm_stay (n0 n1 : Int) (h : n0 = n1) :
    n0 - n1 = 0 := by
  rw [h, Int.sub_self]

theorem observable_subspace_inclusion (dU dV dW : Int)
    (h1 : dU <= dV) (h2 : dV <= dW) :
    dU <= dW :=
  Int.le_trans h1 h2

theorem rotation_step_count_mul (n k : Int) (hn : 0 <= n) (hk : 0 <= k) :
    0 <= n * k :=
  Int.mul_nonneg hn hk

theorem full_unit_interval_moment_cleared : (1 : Int) * 1 * 1 + 0 = 1 := rfl

theorem rank_nullity_invariant (r k n : Int) (h : r + k = n) :
    n - r = k := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem zero_length_interval_zero_moment : (0 : Int) * 0 * 0 = 0 := rfl

end FiniteKoopmanIdent
