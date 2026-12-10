namespace ProteinFrustrationMech

theorem kirchhoff_single_edge_quad (x1 x2 : Int) :
    (x1 * (x1 - x2) + x2 * (x2 - x1)) = (x1 - x2) * (x1 - x2) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul]
  simp only [Int.mul_neg, Int.neg_mul, Int.neg_neg]
  have e1 : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
  rw [e1]
  ac_rfl

theorem kirchhoff_energy_nonneg (x1 x2 : Int) :
    0 <= (x1 - x2) * (x1 - x2) := by
  match Int.le_total 0 (x1 - x2) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -(x1 - x2) := by
      have ht := Int.add_le_add_right h (-(x1 - x2))
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-(x1 - x2)) * (-(x1 - x2)) = (x1 - x2) * (x1 - x2) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem rigid_translation_nullspace (c : Int) :
    (c - c) * (c - c) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem cutoff_extension_monotone (eBase eDelta : Int)
    (hd : 0 <= eDelta) :
    eBase <= eBase + eDelta := by
  have ht := Int.add_le_add_left hd eBase
  rw [Int.add_zero] at ht
  exact ht

theorem extended_minus_base_eq_delta (eBase eExt eDelta : Int)
    (h : eExt = eBase + eDelta) :
    eExt - eBase = eDelta := by
  rw [h, Int.add_comm, Int.add_sub_cancel]

theorem gnm_spring_energy_nonneg (gamma quad : Int)
    (hg : 0 <= gamma) (hq : 0 <= quad) :
    0 <= gamma * quad :=
  Int.mul_nonneg hg hq

theorem esm_twenty_vs_nineteen_mean (sumAll zWt : Int) :
    (sumAll - zWt) - 19 * zWt = sumAll - 20 * zWt := by
  simp only [Int.sub_eq_add_neg]
  have e : 20 * zWt = zWt + 19 * zWt := by
    rw [show (20 : Int) = 1 + 19 by rfl, Int.add_mul, Int.one_mul]
  rw [e, Int.neg_add]
  ac_rfl

theorem mismatch_covariance_trace_nonneg (c1 c2 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 + c2 :=
  Int.add_nonneg h1 h2

theorem residue_frustration_sum_add (f1 f2 f3 : Int) :
    (f1 + f2) + f3 = f1 + (f2 + f3) :=
  Int.add_assoc f1 f2 f3

theorem normal_mode_eigval_ordering (lam1 lam2 : Int)
    (h1 : 0 < lam1) (hle : lam1 <= lam2) :
    0 < lam2 :=
  Int.lt_of_lt_of_le h1 hle

theorem pseudo_inverse_weight_order (lam1 lam2 c : Int)
    (hc : 0 <= c) (hle : lam1 <= lam2) :
    c * lam1 <= c * lam2 :=
  Int.mul_le_mul_of_nonneg_left hle hc

theorem contact_radius_extension_nonneg (rc delta : Int)
    (h : rc <= rc + delta) :
    0 <= delta := by
  have ht := Int.add_le_add_left h (-rc)
  rw [Int.add_left_neg, ← Int.add_assoc, Int.add_left_neg, Int.zero_add] at ht
  exact ht

theorem amino_acid_alphabet_complement : (20 : Int) - 1 = 19 := rfl

theorem local_frustration_neutral_gap (fRes zScore : Int)
    (h : fRes = zScore) :
    fRes - zScore = 0 := by
  rw [h, Int.sub_self]

theorem harmonic_shift_invariance (xi xj shift : Int) :
    (xi + shift) - (xj + shift) = xi - xj := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : xi + shift + (-xj + -shift) = (xi + -xj) + (shift + -shift) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem boltzmann_temperature_pos (kB tK : Int) (hk : 0 < kB) (ht : 0 < tK) :
    0 < kB * tK :=
  Int.mul_pos hk ht

theorem mode_projection_orthog_zero (uDotV : Int) (h : uDotV = 0) :
    uDotV * uDotV = 0 := by
  rw [h, Int.mul_zero]

theorem contact_graph_edge_sym (i j : Int) :
    (i - j) * (i - j) = (j - i) * (j - i) := by
  have he : i - j = -(j - i) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm i (-j)
  rw [he, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem folded_native_energy_lower (eNat eDecoy : Int) (h : eNat <= eDecoy) :
    0 <= eDecoy - eNat :=
  Int.sub_nonneg_of_le h

theorem single_residue_zero_modes : (1 : Int) - 1 = 0 := rfl

end ProteinFrustrationMech
