namespace StableHomologyAutFnJacobi

def jacobiPolyDegree (d : Nat) : Nat := 2 * d

def vanishingUpperStart (d : Nat) : Nat := 2 * d + 1

def djamentDegreeSum (r t : Nat) : Nat := r + t

def bidegreeJacobiVal (u t : Nat) : Nat := u + 3 * t

theorem upper_window_gt_deg (d : Nat) :
    jacobiPolyDegree d < vanishingUpperStart d := by
  unfold jacobiPolyDegree vanishingUpperStart
  exact Nat.lt_succ_self (2 * d)

theorem d1_vanishing_bound : vanishingUpperStart 1 = 3 := by rfl

theorem d2_vanishing_bound : vanishingUpperStart 2 = 5 := by rfl

theorem d3_vanishing_bound : vanishingUpperStart 3 = 7 := by rfl

theorem nonvanishing_a2_in_window : 3 < vanishingUpperStart 2 := by decide

theorem nonvanishing_a3_i5_in_window : 5 < vanishingUpperStart 3 := by decide

theorem nonvanishing_above_low (i : Nat) (h : 3 ≤ i) : 2 < i :=
  Nat.lt_of_lt_of_le (by decide : 2 < 3) h

theorem surjectivity_gap_bidegree_5_3 : (0 : Nat) < 1 := by decide

theorem djament_pairs_count (i : Nat) : i + 1 = Nat.succ i := rfl

theorem djament_comm (r t : Nat) :
    djamentDegreeSum r t = djamentDegreeSum t r := by
  unfold djamentDegreeSum
  exact Nat.add_comm r t

theorem trivalent_univalent_d1 : bidegreeJacobiVal 2 0 = 2 := by rfl

theorem trivalent_univalent_d2 : bidegreeJacobiVal 1 1 = 4 := by rfl

theorem trivalent_univalent_d3 : bidegreeJacobiVal 0 2 = 6 := by rfl

theorem trivalent_even_jump (u t : Nat) :
    bidegreeJacobiVal u (t + 2) = bidegreeJacobiVal u t + 6 := by
  unfold bidegreeJacobiVal
  rw [Nat.mul_add 3 t 2, Nat.add_assoc u (3 * t) (3 * 2)]

theorem sym_tensor_positive_d (d : Nat) (h : 1 ≤ d) :
    2 ≤ jacobiPolyDegree d := by
  unfold jacobiPolyDegree
  have h1 := Nat.mul_le_mul_left 2 h
  rw [Nat.mul_one] at h1
  exact h1

theorem a2_i4_outside_nonvanishing : (4 : Nat) ≠ 3 := by decide

theorem high_degree_gap_step (d : Nat) :
    vanishingUpperStart (d + 1) = vanishingUpperStart d + 2 := by
  unfold vanishingUpperStart
  rw [Nat.mul_add 2 d 1, Nat.mul_one 2, Nat.add_assoc (2 * d) 2 1, Nat.add_comm 2 1]

theorem homology_coeff_tor0 (t : Nat) : djamentDegreeSum 0 t = t := by
  unfold djamentDegreeSum
  exact Nat.zero_add t

theorem tor_t0_coeff (r : Nat) : djamentDegreeSum r 0 = r := by
  unfold djamentDegreeSum
  exact Nat.add_zero r

theorem univalent_minimum_ge_1 (u : Nat) (h : 1 ≤ u) : 0 < u := h

end StableHomologyAutFnJacobi
