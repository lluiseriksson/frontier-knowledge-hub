namespace RandomHypergraphMatch

theorem matching_agreement_centered (p q : Int) :
    2 * (p * q + (1 - p) * (1 - q)) = 1 + (2 * p - 1) * (2 * q - 1) := by
  have hL : 2 * (p * q + (1 - p) * (1 - q)) =
      4 * p * q + -(2 * p) + -(2 * q) + 2 := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
    have s4 : 2 * (p * q) + 2 * (p * q) = 4 * p * q := by
      rw [← Int.add_mul, show (2 : Int) + 2 = 4 by rfl, Int.mul_assoc]
    have f0 : 2 * (p * q) + (2 + -(2 * p) + (-(2 * q) + 2 * (p * q))) =
        (2 * (p * q) + 2 * (p * q)) + -(2 * p) + -(2 * q) + 2 := by ac_rfl
    rw [f0, s4]
  have hR : 1 + (2 * p - 1) * (2 * q - 1) =
      4 * p * q + -(2 * p) + -(2 * q) + 2 := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
    have s4 : 2 * p * (2 * q) = 4 * p * q := by ac_rfl
    rw [s4]
    have f0 : 1 + (4 * p * q + -(2 * q) + (-(2 * p) + 1)) =
        4 * p * q + -(2 * p) + -(2 * q) + (1 + 1) := by ac_rfl
    rw [f0, show (1 : Int) + 1 = 2 by rfl]
  rw [hL, hR]

theorem same_side_bias_above_half (p q : Int)
    (h : 0 <= (2 * p - 1) * (2 * q - 1)) :
    1 <= 2 * (p * q + (1 - p) * (1 - q)) := by
  rw [matching_agreement_centered p q]
  have ht := Int.add_le_add_left h 1
  rw [Int.add_zero] at ht
  exact ht

theorem bernoulli_complement_sum (p : Int) :
    p + (1 - p) = 1 := by
  rw [Int.add_comm, Int.sub_add_cancel]

theorem matching_size_pos (b1 b2 f : Int)
    (h1 : 0 <= b1) (h2 : 0 <= b2) (hf : 0 <= f) :
    0 <= b1 * b2 * f :=
  Int.mul_nonneg (Int.mul_nonneg h1 h2) hf

theorem matching_step_numerator_nonneg (n1 n2 m : Int)
    (h1 : m <= n1) (h2 : m <= n2) :
    0 <= (n1 - m) * (n2 - m) :=
  Int.mul_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem hypergraph_uniformity_ge_three (h : Int) (hh : 3 <= h) :
    1 <= h - 2 := by
  have ht := Int.add_le_add_right hh (-2)
  rw [show (3 : Int) + -2 = 1 by rfl] at ht
  simpa only [Int.sub_eq_add_neg] using ht

theorem hyperedge_pair_inv_sym (x y : Int) :
    (x - y) * (x - y) = (y - x) * (y - x) := by
  have he : x - y = -(y - x) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm x (-y)
  rw [he, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem induced_subhypergraph_size_monotone (m1 m2 : Int)
    (h : m1 <= m2) :
    0 <= m2 - m1 :=
  Int.sub_nonneg_of_le h

theorem expected_iso_factor_nonneg (mm expNeg : Int)
    (hm : 0 <= mm) (he : 0 <= expNeg) :
    0 <= mm * expNeg :=
  Int.mul_nonneg hm he

theorem two_factor_prob_bounds (p : Int) (h0 : 0 <= p) (h1 : p <= 1) :
    0 <= p * (1 - p) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem complete_3_uniform_four_verts : (4 : Nat) * 3 * 2 / 6 = 4 := rfl

theorem paschal_step_hyperedges (a b c : Int) (h : a + b = c) :
    c - a = b := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem threshold_sequence_ratio_gap (cn logn : Int) (h : cn <= logn) :
    0 <= logn - cn :=
  Int.sub_nonneg_of_le h

theorem injective_matching_domain_le (m n : Int) (h : m <= n) :
    0 <= n - m :=
  Int.sub_nonneg_of_le h

theorem symmetry_exchange_hypergraphs (p q : Int) :
    p * q + (1 - p) * (1 - q) = q * p + (1 - q) * (1 - p) := by
  rw [Int.mul_comm p q, Int.mul_comm (1 - p) (1 - q)]

theorem disjoint_edge_indep_prod (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

private def factNat : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

theorem bijection_factorial_pos (m : Nat) :
    1 <= factNat m := by
  induction m with
  | zero => exact Nat.le_refl 1
  | succ k ih => exact Nat.mul_pos (Nat.succ_pos k) ih

theorem variance_second_moment_bound (eN eN2 : Int) (h : eN <= eN2) :
    0 <= eN2 - eN :=
  Int.sub_nonneg_of_le h

theorem chebyshev_bound_indicator (var m : Int)
    (hv : 0 <= var) (hm : 0 < m) :
    0 <= var ∧ 0 < m :=
  ⟨hv, hm⟩

theorem empty_matching_one : (1 : Nat) * 1 = 1 := rfl

end RandomHypergraphMatch
