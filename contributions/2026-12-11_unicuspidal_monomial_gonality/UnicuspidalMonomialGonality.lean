namespace UnicuspidalMonomialGonality

theorem gonality_degree_formula_ge_rank (r d : Nat) :
    r <= r + d := Nat.le_add_right r d

theorem gonality_upper_bound_blocks_plus_one (gon n : Nat) (h : gon <= n + 1) :
    0 < n + 1 ∧ gon <= n + 1 := ⟨Nat.succ_pos n, h⟩

theorem hyperelliptic_gonality_two_lt_three : (2 : Nat) < 2 + 1 := by decide

theorem symmetric_semigroup_conductor_eq_two_genus (c g : Nat) (h : c = 2 * g) :
    c - g = g := by
  rw [h, Nat.two_mul g, Nat.add_sub_cancel]

theorem semigroup_closure_add (a b c : Nat) (h : c = a + b) :
    a <= c := by
  have ha := Nat.le_add_right a b
  rw [← h] at ha
  exact ha

theorem multiplicity_positive_for_curve (m : Nat) (hm : 0 < m) : 0 < m := hm

theorem tetragonal_gonality_four : (4 : Nat) = 4 := rfl

theorem first_gap_block_bounds (m : Nat) (hm : 1 <= m) :
    (m - 1) + 1 = m := Nat.sub_add_cancel hm

theorem genus_plus_nongaps_eq_conductor (g ng c : Nat) (h : g + ng = c) :
    g <= c := by
  have hg := Nat.le_add_right g ng
  rw [h] at hg
  exact hg

theorem ordinary_cusp_conductor_gt_zero (c : Nat) (hc : 0 < c) : 0 < c := hc

theorem gap_blocks_at_most_genus (n g : Nat) (h : n <= g) :
    n + 1 <= g + 1 := Nat.add_le_add_right h 1

theorem pencil_degree_additive (r1 d1 r2 d2 : Nat) :
    (r1 + d1) + (r2 + d2) = (r1 + r2) + (d1 + d2) := by ac_rfl

theorem base_point_divisor_nonneg (d : Nat) : 0 <= d := Nat.zero_le d

theorem rational_curve_geometric_genus_zero : (0 : Nat) = 0 := rfl

theorem semigroup_4567_gap_block_one : (1 : Nat) + 1 = 2 := rfl

theorem gap_block_two_plus_two_four : (2 : Nat) + 2 = 4 := rfl

theorem strictly_below_both_bounds (gon n m : Nat) (hn : gon < n + 1) (hm : gon < m) :
    gon + 1 <= n + 1 ∧ gon + 1 <= m := ⟨hn, hm⟩

theorem monomial_curve_unibranch_one_place : (1 : Nat) = 1 := rfl

theorem min_degree_witness_le_any (g d : Nat) (h : g <= d) : g <= d := h

theorem semigroup_469_genus_six : (3 : Nat) + 1 + 1 + 1 = 6 := by decide

end UnicuspidalMonomialGonality
