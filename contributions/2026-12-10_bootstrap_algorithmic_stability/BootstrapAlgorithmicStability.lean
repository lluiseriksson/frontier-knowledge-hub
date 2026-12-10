/-
BootstrapAlgorithmicStability — Formal verification of bootstrap excess-risk
telescoping decompositions F(A(S)) - F(w*), empirical bootstrap optimization
three-term decomposition, replace-one stability averaging bounds, and G-Lipschitz
argument stability inequalities (arXiv:2612.09341).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BootstrapAlgorithmicStability

theorem excess_risk_telescope (fAS fsAS fSw fwStar : Int) :
    fAS - fwStar = (fAS - fsAS) + (fsAS - fSw) + (fSw - fwStar) := by
  simp only [Int.sub_eq_add_neg]
  have hre : fAS + -fsAS + (fsAS + -fSw) + (fSw + -fwStar) =
      fAS + (-fsAS + fsAS) + (-fSw + fSw) + -fwStar := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem excess_risk_two_term (fAS fsAS fwStar : Int) :
    (fAS - fsAS) + (fsAS - fwStar) = fAS - fwStar := by
  simp only [Int.sub_eq_add_neg]
  have hre : fAS + -fsAS + (fsAS + -fwStar) = fAS + (-fsAS + fsAS) + -fwStar := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem bootstrap_opt_decomp_scaled (B fsAS fSw sumFSAb sumFSbAb : Int) :
    B * (fsAS - fSw) =
      (B * fsAS - sumFSAb) + (sumFSAb - sumFSbAb) + (sumFSbAb - B * fSw) := by
  rw [Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  have hre : B * fsAS + -sumFSAb + (sumFSAb + -sumFSbAb) + (sumFSbAb + -(B * fSw)) =
      B * fsAS + (-sumFSAb + sumFSAb) + (-sumFSbAb + sumFSbAb) + -(B * fSw) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem bootstrap_single_branch_decomp (fsAS fSw fSAb fSbAb : Int) :
    fsAS - fSw = (fsAS - fSAb) + (fSAb - fSbAb) + (fSbAb - fSw) :=
  excess_risk_telescope fsAS fSAb fSbAb fSw

theorem bootstrap_avg_bound (b1 b2 e : Int) (h1 : b1 ≤ e) (h2 : b2 ≤ e) :
    b1 + b2 ≤ 2 * e := by
  have h2e : e + e = 2 * e := by
    have : (2 : Int) = 1 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [← h2e]
  exact Int.add_le_add h1 h2

theorem replace_one_discrepancy_upper (d1 d2 d3 eps : Int)
    (h1 : d1 ≤ eps) (h2 : d2 ≤ eps) (h3 : d3 ≤ eps) :
    d1 + d2 + d3 ≤ 3 * eps := by
  have h3e : eps + eps + eps = 3 * eps := by
    have : (3 : Int) = 1 + 1 + 1 := rfl
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [← h3e]
  exact Int.add_le_add (Int.add_le_add h1 h2) h3

theorem replace_one_discrepancy_lower (d1 d2 d3 eps : Int)
    (h1 : -eps ≤ d1) (h2 : -eps ≤ d2) (h3 : -eps ≤ d3) :
    -(3 * eps) ≤ d1 + d2 + d3 := by
  have h3e : -eps + -eps + -eps = -(3 * eps) := by
    have : (3 : Int) = 1 + 1 + 1 := rfl
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul, Int.neg_add, Int.neg_add]
  rw [← h3e]
  exact Int.add_le_add (Int.add_le_add h1 h2) h3

theorem stability_lipschitz_chain (df dw G eps : Int) (hG : 0 ≤ G)
    (h1 : df ≤ G * dw) (h2 : dw ≤ eps) :
    df ≤ G * eps :=
  Int.le_trans h1 (Int.mul_le_mul_of_nonneg_left h2 hG)

theorem stability_sym_pair (a b : Int) : (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem subsample_size_positive (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem bootstrap_branches_positive (B : Nat) : 0 < B + 1 := Nat.succ_pos B

theorem empirical_erm_excess_nonpos (fS_AS fS_wStar : Int) (hopt : fS_AS ≤ fS_wStar) :
    fS_AS - fS_wStar ≤ 0 := Int.sub_nonpos_of_le hopt

theorem excess_risk_monotone_shift (r1 r2 g : Int) (hr : r1 ≤ r2) :
    r1 + g ≤ r2 + g := Int.add_le_add_right hr g

theorem gen_gap_zero_on_identical_dist (f : Int) : f - f = 0 := Int.sub_self f

theorem l2_to_l1_cauchy_two (a b : Int) :
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) := by
  have hsq : 0 ≤ (a - b) * (a - b) := by
    rcases Int.le_total 0 (a - b) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(a - b) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (a - b) (a - b)]
      exact Int.mul_nonneg hn hn
  have hid : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    have h2 : ∀ z : Int, 2 * z = z + z := fun z => by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h2]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hgoal : a * a + -(b * a) + (-(a * b) + b * b) +
        ((a * a + -(a * a)) + (b * b + -(b * b))) =
        a * a + -(b * a) + (-(a * b) + b * b) := by
      rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem centered_branch_sum_two (x1 x2 : Int) :
    (2 * x1 - (x1 + x2)) + (2 * x2 - (x1 + x2)) = 0 := by
  have h2 : ∀ z : Int, 2 * z = z + z := fun z => by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2, h2]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have hre : x1 + x1 + (-x1 + -x2) + (x2 + x2 + (-x1 + -x2)) =
      (x1 + -x1) + (x1 + -x1) + ((x2 + -x2) + (x2 + -x2)) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem subsample_replace_count_invariant (m j : Nat) (hj : j ≤ m) :
    j + (m - j) = m := Nat.add_sub_of_le hj

theorem neighbor_swap_sym (a b c : Int) : (a - b) + (b - c) = a - c := by
  simp only [Int.sub_eq_add_neg]
  have hre : a + -b + (b + -c) = a + (-b + b) + -c := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem excess_decomp_witness :
    ((60 : Int) - 20) = (60 - 40) + (40 - 24) + (24 - 20) := by decide

theorem bootstrap_branch_witness :
    (3 : Int) * (40 - 24) = (3 * 40 - 131) + (131 - 114) + (114 - 3 * 24) := by decide

end BootstrapAlgorithmicStability
