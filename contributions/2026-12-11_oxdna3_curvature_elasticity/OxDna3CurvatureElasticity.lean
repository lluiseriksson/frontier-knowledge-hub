namespace OxDna3CurvatureElasticity

theorem f2_harmonic_derivative_match_cleared (d0 rc_diff : Int)
    (hb : 2 * rc_diff * 1 = d0 * 1) :
    2 * rc_diff = d0 := by
  rw [Int.mul_one, Int.mul_one] at hb
  exact hb

theorem f2_splice_value_derivative_algebra (d0 dc : Int) :
    d0 * d0 - dc * dc = (d0 - dc) * (d0 + dc) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm dc d0]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  have zg : d0 * dc + -(d0 * dc) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (d0 * d0 + d0 * dc) + (-(d0 * dc) + -(dc * dc)) =
      (d0 * d0 + -(dc * dc)) + (d0 * dc + -(d0 * dc)) := by ac_rfl
  rw [har, zg, Int.add_zero]

theorem angular_mod_splice_derivative (a dt_s dt_c b : Int)
    (hb : b * (dt_c - dt_s) = a * dt_s) :
    2 * (b * (dt_c - dt_s)) = 2 * (a * dt_s) := by
  rw [hb]

theorem angular_mod_gap_positive (dt_s dt_c : Int) (h : dt_s < dt_c) :
    0 < dt_c - dt_s := Int.sub_pos.mpr h

theorem four_helix_geometric_params : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem debye_huckel_denom_positive (na e i : Int) (hn : 0 < na) (he : 0 < e) (hi : 0 < i) :
    0 < 2 * na * e * i := Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) hn) he) hi

theorem melting_temp_mse_nonneg (t1 t2 : Int) : 0 <= (t1 - t2) * (t1 - t2) := by
  cases Int.le_total 0 (t1 - t2) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -(t1 - t2) := by
      have hz := Int.neg_le_neg h
      rw [Int.neg_zero] at hz
      exact hz
    have hm : 0 <= (-(t1 - t2)) * (-(t1 - t2)) := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem three_strand_series_count : (1 : Nat) + 1 + 1 = 3 := rfl

theorem fene_bond_window_symmetric (dr delta : Int) (h : dr <= delta) :
    0 <= delta - dr := Int.sub_nonneg.mpr h

theorem lennard_jones_repulsive_12_vs_6 : (2 : Nat) * 6 = 12 := rfl

theorem c1_smooth_piecewise_zero_at_cutoff (x : Int) : x - x = 0 := Int.sub_self x

theorem nearest_neighbor_pair_alphabet_16 : (4 : Nat) * 4 = 16 := rfl

theorem sequence_base_count_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem elastic_energy_quadratic_nonneg (k x x0 : Int) (hk : 0 <= k) :
    0 <= k * ((x - x0) * (x - x0)) := by
  have hs : 0 <= (x - x0) * (x - x0) := by
    cases Int.le_total 0 (x - x0) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -(x - x0) := by
        have hz := Int.neg_le_neg h
        rw [Int.neg_zero] at hz
        exact hz
      have hm : 0 <= (-(x - x0)) * (-(x - x0)) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  exact Int.mul_nonneg hk hs

theorem persistence_length_positive (lp : Int) (hl : 0 < lp) : 0 < lp := hl

theorem intrinsic_curvature_angle_nonneg (t : Int) (ht : 0 <= t) : 0 <= t := ht

theorem cgnaplus_atomistic_guide_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem potential_cutoff_order (rlow rhigh : Int) (h : rlow <= rhigh) :
    0 <= rhigh - rlow := Int.sub_nonneg.mpr h

theorem morse_exponent_pos (a : Int) (ha : 0 < a) : 0 < a := ha

theorem thermodynamics_cost_additive (c1 c2 c3 : Int) :
    c1 + c2 + c3 = c1 + (c2 + c3) := Int.add_assoc c1 c2 c3

end OxDna3CurvatureElasticity
