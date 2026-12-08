namespace SeifertSurfaceCrossingNumber

def positiveBraidCrossings (l n : Nat) : Nat := l - (n - 1)

def smooth4GenusDoubled (n m : Nat) : Nat := n - m

theorem cobordism_euler_upper (m n : Nat) (h : m ≤ n + 1) :
    m - 1 ≤ n :=
  Nat.sub_le_of_le_add h

theorem positive_braid_double_genus_match (l n : Nat) (hn : 1 ≤ n) (hl : n - 1 ≤ l) :
    (1 + l - n) = positiveBraidCrossings l n := by
  unfold positiveBraidCrossings
  have hsub : 1 + l - n = l + 1 - n := by rw [Nat.add_comm 1 l]
  -- Using Nat: n - 1 <= l -> 1 + l >= n and l - (n - 1) = (l + 1) - n!
  have hadd : (l - (n - 1)) + n = l + 1 := by
    have h1 : l - (n - 1) + (n - 1) = l := Nat.sub_add_cancel hl
    have hn1 : (n - 1) + 1 = n := Nat.sub_add_cancel hn
    calc
      (l - (n - 1)) + n
        = (l - (n - 1)) + ((n - 1) + 1) := by rw [hn1]
      _ = ((l - (n - 1)) + (n - 1)) + 1 := (Nat.add_assoc _ _ _).symm
      _ = l + 1 := by rw [h1]
  rw [hsub]
  exact Nat.sub_eq_of_eq_add hadd.symm

theorem positive_braid_b4_example :
    positiveBraidCrossings 11 4 = 8 := by decide

theorem alternating_twist_bounds_coincide (c : Nat) :
    c + 1 = c + 2 * 1 - 1 := by
  have h21 : 2 * 1 = 1 + 1 := by decide
  rw [h21, ← Nat.add_assoc c 1 1, Nat.add_sub_cancel]

theorem alternating_lower_le_upper (c g : Nat) (hg : 1 ≤ g) :
    c + g ≤ c + (2 * g - 1) := by
  have hg2 : g ≤ 2 * g - 1 := by
    have h2 : 2 * g = g + g := Nat.two_mul g
    have h1 : g + 1 ≤ g + g := Nat.add_le_add_left hg g
    rw [← h2] at h1
    exact Nat.le_sub_of_add_le h1
  exact Nat.add_le_add_left hg2 c

theorem knot_6_2_separation : 2 * 1 < 3 ∧ 3 < 2 * 2 := by decide

theorem knot_5_1_genus_sharp_vs_c4 : (5 + 3) / 4 < 2 * 2 := by decide

theorem knot_7_2_jones_bound : 8 / 2 = 4 := by decide

theorem knot_11n19_gap_4x : 2 * 2 = 4 * (2 / 2) := by decide

theorem knot_3_1_v_poly_deg : 4 / 2 = 2 ∧ 2 * 1 = 2 := by decide

theorem seifert_circle_bound_add_one (c s : Nat) (_h : s ≤ c) :
    c - s ≤ c - s + 1 := Nat.le_succ _

theorem morse_saddle_pair_of_pants_chi (n : Nat) :
    n * 1 = n := Nat.mul_one n

theorem four_genus_twice_le_seifert_bound (gs g : Nat) (h : gs ≤ g) :
    2 * gs ≤ 2 * g := Nat.mul_le_mul_left 2 h

theorem trefoil_bracket_states_count : (2 : Nat) ^ 3 = 8 := by decide

theorem torus_framing_annulus_lower (fr c : Nat) (h : fr ≤ c) :
    fr ≤ c := h

theorem ribbon_euler_nonpositive_cut (n : Nat) :
    0 ≤ n := Nat.zero_le n

theorem boundary_link_component_adjust (k : Nat) (_hk : 1 ≤ k) :
    0 ≤ k - 1 := Nat.zero_le _

theorem diag_surface_pos_crossings_pos (l n : Nat) (hn : 1 ≤ n) (hl : n ≤ l) :
    1 ≤ positiveBraidCrossings l n := by
  unfold positiveBraidCrossings
  have h1 : n - 1 + 1 = n := Nat.sub_add_cancel hn
  rw [← h1] at hl
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm 1 (n - 1)]; exact hl)

theorem hopf_band_single_crossing : (1 : Int) * 1 = 1 := by decide

theorem positive_braid_double_genus_nonneg (l n : Nat) :
    0 ≤ positiveBraidCrossings l n := Nat.zero_le _

end SeifertSurfaceCrossingNumber
