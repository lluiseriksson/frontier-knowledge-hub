namespace CrosscutDiscovery

theorem span_diff_factorization (w pdnew ddiff1 : Int) :
    w * (pdnew - pdnew * ddiff1) = w * pdnew * (1 - ddiff1) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  ac_rfl

theorem span_term_nonneg (w pdnew ddiff1 : Int)
    (hw : 0 <= w) (hp : 0 <= pdnew) (hd : ddiff1 <= 1) :
    0 <= w * pdnew * (1 - ddiff1) := by
  exact Int.mul_nonneg (Int.mul_nonneg hw hp) (Int.sub_nonneg_of_le hd)

theorem monotonicity_two_pairs (g1 g2 : Int) (h1 : 0 <= g1) (h2 : 0 <= g2) :
    0 <= g1 + g2 :=
  Int.add_nonneg h1 h2

theorem significance_difference_add (fG sig : Int) :
    (fG + sig) - fG = sig := by
  simp only [Int.sub_eq_add_neg]
  have h : (fG + sig) + -fG = sig + (fG + -fG) := by ac_rfl
  rw [h, Int.add_right_neg, Int.add_zero]

theorem partition_cross_within_identity (sigAB sigBA sigCirc : Int) :
    (sigAB + sigBA) + sigCirc = sigAB + (sigBA + sigCirc) :=
  Int.add_assoc sigAB sigBA sigCirc

theorem within_part_nonneg (sig sigCross : Int) (h : sigCross <= sig) :
    0 <= sig - sigCross :=
  Int.sub_nonneg_of_le h

theorem cross_part_le_total (sigAB sigBA sigCirc : Int) (h : 0 <= sigCirc) :
    sigAB + sigBA <= (sigAB + sigBA) + sigCirc := by
  have h1 := Int.add_le_add_left h (sigAB + sigBA)
  simpa only [Int.add_zero] using h1

theorem regression_weight_nonneg_num (q0 q1 : Int) (h : q1 <= q0) :
    0 <= q0 - q1 :=
  Int.sub_nonneg_of_le h

theorem regression_weight_le_one_num (q0 q1 varY : Int)
    (h1 : q0 <= varY) (h2 : 0 <= q1) :
    q0 - q1 <= varY := by
  have hd : varY - (q0 - q1) = (varY - q0) + q1 := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  apply Int.le_of_sub_nonneg
  rw [hd]
  exact Int.add_nonneg (Int.sub_nonneg_of_le h1) h2

theorem span_increases_with_span (w pdnew p1 p2 : Int)
    (hw : 0 <= w) (hp : 0 <= pdnew) (hord : p2 <= p1) :
    w * pdnew * (1 - p1) <= w * pdnew * (1 - p2) := by
  apply Int.mul_le_mul_of_nonneg_left
  · apply Int.sub_le_sub_left hord
  · exact Int.mul_nonneg hw hp

theorem span_decreases_with_new_dist (w factor pA pB : Int)
    (hw : 0 <= w) (hf : 0 <= factor) (hp : pA <= pB) :
    (w * pA) * factor <= (w * pB) * factor := by
  apply Int.mul_le_mul_of_nonneg_right
  · exact Int.mul_le_mul_of_nonneg_left hp hw
  · exact hf

theorem single_edge_distance_drop (dOld dNew : Nat) (h : 1 + dNew < dOld) :
    dNew + 1 < dOld := by
  rw [Nat.add_comm]
  exact h

theorem triangle_shortcut_nonneg (da db : Nat) :
    1 <= 1 + da + db := by
  have h : 1 <= 1 + (da + db) := Nat.le_add_right 1 (da + db)
  rw [Nat.add_assoc]
  exact h

theorem accessibility_edge_bound_monotone (oldTerm newTerm weight : Int)
    (hw : 0 <= weight) (h : oldTerm <= newTerm) :
    weight * oldTerm <= weight * newTerm :=
  Int.mul_le_mul_of_nonneg_left h hw

theorem add_zero_weight_pair_no_gain (oldTerm newTerm : Int) :
    0 * (newTerm - oldTerm) = 0 :=
  Int.zero_mul _

theorem directional_symmetry_sum (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem disconnected_pair_gain (w newTerm : Int) (hw : 0 <= w) (hn : 0 <= newTerm) :
    0 <= w * (newTerm - 0) := by
  rw [Int.sub_zero]
  exact Int.mul_nonneg hw hn

theorem two_link_incremental_gain (f0 f1 f2 : Int) :
    (f1 - f0) + (f2 - f1) = f2 - f0 := by
  have hL : (f1 - f0) + (f2 - f1) = f2 + -f0 + (f1 + -f1) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  rfl

theorem submodularity_gap_def (g1 g2 g12 : Int) (h : g12 <= g1 + g2) :
    0 <= (g1 + g2) - g12 :=
  Int.sub_nonneg_of_le h

theorem rho_power_monotone_step (rho p : Int) (_hr0 : 0 <= rho) (hr1 : rho <= 1) (hp : 0 <= p) :
    rho * p <= p := by
  have h1 := Int.mul_le_mul_of_nonneg_right hr1 hp
  simpa only [Int.one_mul] using h1

end CrosscutDiscovery
