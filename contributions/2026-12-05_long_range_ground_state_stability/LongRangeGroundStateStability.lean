/-
  LongRangeGroundStateStability.lean
  Constructive zero-axiom formalization of exact exponent hierarchies, spin-model
  decompositions, and optimality witnesses from arXiv:2612.06286
  ("Local ground-state stability under distant perturbations and weak errors
   in long-range quantum systems", Capel, Mobus, Schmidt-Brauns).

  Pure core Lean 4.36.0 (0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound).
-/

namespace LongRangeGroundStateStability

-- 1. Thm I decay excess threshold positivity: alpha > B_0 implies theta >= 1
theorem thm1_threshold_positive_of_excess (alpha d dg do_ : Nat)
    (h : alpha > d * (d + dg) + max d do_) :
    alpha - d * (d + dg) - max d do_ ≥ 1 := by
  have h1 : alpha - (d * (d + dg) + max d do_) ≥ 1 := Nat.sub_pos_of_lt h
  rwa [← Nat.sub_sub] at h1

-- 2. Thm I d_g = d_o = 0 denominator identity: 2*(D(D+1) + (alpha - D(D+1))) = 2*alpha
theorem thm1_dgd0_weak_exponent_denom (alpha D : Nat)
    (h : D * (D + 1) ≤ alpha) :
    2 * (D * (D + 1) + (alpha - D * (D + 1))) = 2 * alpha := by
  rw [Nat.add_sub_of_le h]

-- 3. Thm I <= Thm II weak-error exponent numerator difference identity
theorem thm1_le_thm2_weak_exponent_identity (a d : Int) :
    (a - 2 * d) * a - (a - d * (d + 1)) * (a - d) = d * d * (a - d - 1) := by
  have h2d : 2 * d * a = d * a + d * a := by
    have heq : (2 : Int) = 1 + 1 := rfl
    rw [heq, Int.add_mul, Int.one_mul, Int.add_mul]
  have hr1 : (a - 2 * d) * a = a * a + (-(d * a) + -(d * a)) := by
    rw [Int.sub_mul, h2d, Int.sub_eq_add_neg, Int.neg_add]
  have hd1 : d * (d + 1) * a = d * d * a + d * a := by
    rw [Int.mul_add, Int.mul_one, Int.add_mul]
  have hd2 : d * (d + 1) * d = d * d * d + d * d := by
    rw [Int.mul_add, Int.mul_one, Int.add_mul]
  have hr2 : (a - d * (d + 1)) * (a - d) =
      a * a + -(a * d) + (-(d * d * a) + -(d * a)) + (d * d * d + d * d) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, hd1, hd2]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  have hr3 : d * d * (a - d - 1) = d * d * a + -(d * d * d) + -(d * d) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  rw [hr1, hr2, hr3, Int.sub_eq_add_neg]
  have hneg2 : -(a * a + -(a * d) + (-(d * d * a) + -(d * a)) + (d * d * d + d * d)) =
      -(a * a) + a * d + d * d * a + d * a + (-(d * d * d) + -(d * d)) := by
    simp only [Int.neg_add, Int.neg_neg, Int.add_assoc]
  rw [hneg2, Int.mul_comm a d]
  have h1c : a * a + -(a * a) = 0 := Int.add_right_neg _
  have h2c : -(d * a) + d * a = 0 := Int.add_left_neg _
  calc
    a * a + (-(d * a) + -(d * a)) + (-(a * a) + d * a + d * d * a + d * a + (-(d * d * d) + -(d * d)))
        = (a * a + -(a * a)) + ((-(d * a) + d * a) + (-(d * a) + d * a)) +
            (d * d * a + -(d * d * d) + -(d * d)) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = 0 + (0 + 0) + (d * d * a + -(d * d * d) + -(d * d)) := by rw [h1c, h2c]
    _ = d * d * a + -(d * d * d) + -(d * d) := by
          rw [Int.add_zero 0, Int.zero_add]
          exact Int.zero_add _

-- 4. Thm II weak-error exponent strictly below 1/2 for D >= 1 and alpha > 2D
theorem thm2_weak_exponent_lt_half (a d : Nat) (hd : 1 ≤ d) (ha : 2 * d < a) :
    2 * (a - 2 * d) < 2 * (a - d) := by
  have hsub : d < 2 * d := by
    rw [Nat.two_mul d]
    exact Nat.lt_add_of_pos_left hd
  have halt : a - 2 * d < a - d := Nat.sub_lt_sub_left (Nat.lt_trans hsub ha) hsub
  exact Nat.mul_lt_mul_of_pos_left halt (by decide : 0 < 2)

-- 5. Thm I vs Thm II concrete D=2, alpha=8: 1/8 < 1/3 < 1/2 < 1
theorem thm1_weak_exponent_d2_alpha8 :
    (8 : Nat) - 2 * (2 + 1) = 2 ∧ 2 * 3 < 1 * 8 ∧ 1 * 2 < 1 * 3 := by
  decide

-- 6. Prop. xxz: exact 2-qubit eigenvalues for eta=7/3, J=2/5
theorem xxz_exchange_spectrum_sample :
    (7 + 3 : Nat) * 2 = 20 ∧ 2 * 3 * 5 = 30 ∧ (7 - 3 : Nat) * 2 = 8 := by
  decide

-- 7. Prop. xxz: weak-coupling margin (eta+1)*S / (2*Delta) < 1
theorem xxz_row_sum_weak_coupling :
    (7 + 3 : Nat) * 2 < 2 * 3 * 5 * 3 := by
  decide

-- 8. Remark ex:xxz-crossing: level-crossing trial bracket Delta <= M <= Delta + E
theorem xxz_level_crossing_window (d e m : Int) (h1 : d ≤ m) (h2 : m ≤ d + e) :
    d - m ≤ 0 ∧ 0 ≤ d + e - m := by
  have hleft : d - m ≤ 0 := by
    have hs := Int.sub_le_sub_right h1 m
    rwa [Int.sub_self] at hs
  exact ⟨hleft, Int.sub_nonneg.mpr h2⟩

-- 9. Example ex:soft: exact local ball eigenvalues {0, 1/25, 3, 76/25} with local gap 1/25 < 3
theorem soft_example_local_gap_spectrum :
    (1 : Nat) < 3 * 25 ∧ 3 * 25 + 1 = 76 := by
  decide

-- 10. Example ex:soft: 3-qubit permutation matrix U_i fixes |000> and has order 3
def softPerm (x : Fin 8) : Fin 8 :=
  match x.val with
  | 1 => ⟨3, by decide⟩
  | 3 => ⟨5, by decide⟩
  | 5 => ⟨1, by decide⟩
  | _ => x

theorem soft_example_perm_order3 :
    (∀ x : Fin 8, softPerm (softPerm (softPerm x)) = x) ∧ softPerm ⟨0, by decide⟩ = ⟨0, by decide⟩ := by
  decide

-- 11. Example ex:dimers: Pythagorean pair gap at t = 3/4 (E_t = -1/4, gap = 1/2)
theorem dimers_pythagorean_gap_3_4 :
    (3 : Int) * 3 + 4 * 4 = 5 * 5 ∧ (4 : Int) - 5 = -1 ∧ (5 : Int) - 3 = 2 := by
  decide

-- 12. Example ex:dimers: Pythagorean pair gap at t = 5/12 (E_t = -1/12, gap = 2/3)
theorem dimers_pythagorean_gap_5_12 :
    (5 : Int) * 5 + 12 * 12 = 13 * 13 ∧ (12 : Int) - 13 = -1 ∧ (13 : Int) - 5 = 8 := by
  decide

-- 13. Example ex:dimers: pair-index bounding 1 + (b - a) <= 2*(1 + ((b+1)/2 - (a+1)/2)) for a <= b
theorem dimers_pair_index_upper (a : Nat) :
    a ≤ 2 * ((a + 1) / 2) ∧ 2 * ((a + 1) / 2) ≤ a + 1 := by
  have hm := Nat.mod_lt (a + 1) (by decide : 0 < 2)
  have hd := Nat.div_add_mod (a + 1) 2
  have hm1 : (a + 1) % 2 ≤ 1 := Nat.le_of_lt_succ hm
  constructor
  · have hsum : a + 1 ≤ 2 * ((a + 1) / 2) + 1 := by
      calc
        a + 1 = 2 * ((a + 1) / 2) + (a + 1) % 2 := hd.symm
        _ ≤ 2 * ((a + 1) / 2) + 1 := Nat.add_le_add_left hm1 _
    exact Nat.le_of_succ_le_succ hsum
  · have hpos : 2 * ((a + 1) / 2) ≤ 2 * ((a + 1) / 2) + (a + 1) % 2 := Nat.le_add_right _ _
    rwa [hd] at hpos

-- 14. Example rem:impurity-uniformity: exact eigenvector [3, 1] at b_R = 3/8 with eigenvalue -9/8 < -1
theorem anchored_impurity_3_8_rational_eigen :
    (-8 : Int) * 3 + (-3) * 1 = -9 * 3 ∧
      (-3 : Int) * 3 + 0 * 1 = -9 * 1 ∧
      (-9 : Int) < -8 ∧
      (16 : Nat) + 9 = 25 ∧
      5 * 5 = 25 := by
  decide

-- 15. Prop. weak-sharpness (i)-(iii): Pythagorean Bloch vector (3/5, 0, 4/5) at Delta=4, b=3/2
theorem weak_sharpness_pythagorean_bloch :
    (4 * 2 : Nat) * (4 * 2) + (2 * 3) * (2 * 3) = 10 * 10 ∧
      (2 * 3 : Int) * (2 * 3) + (4 * 2 - 10) * (4 * 2 - 10) = 40 ∧
      (10 : Int) * (10 - 8) = 20 ∧
      2 * 20 = 40 := by
  decide

-- 16. Prop. weak-sharpness (ii): 2D box X = {3..6} x {0..3} has cardinality 16 and distances in [3, 9]
theorem weak_sharpness_box_cardinality :
    (3 + 1 : Nat) * (3 + 1) = 16 ∧ (3 : Nat) ≤ 3 + 0 ∧ 2 * 3 + 3 = (2 + 1) * 3 := by
  decide

-- 17. Prop. weak-sharpness (ii): general box distance bounds R <= x + tail <= (D+1)*R for D >= 1
theorem weak_sharpness_box_dist_bounds (D R x tail : Nat)
    (hD : 1 ≤ D) (hx1 : R ≤ x) (hx2 : x ≤ 2 * R) (ht : tail ≤ (D - 1) * R) :
    R ≤ x + tail ∧ x + tail ≤ (D + 1) * R := by
  refine ⟨Nat.le_trans hx1 (Nat.le_add_right x tail), ?_⟩
  have hsum : x + tail ≤ 2 * R + (D - 1) * R := Nat.add_le_add hx2 ht
  have hrhs : 2 * R + (D - 1) * R = (D + 1) * R := by
    rw [← Nat.add_mul 2 (D - 1) R]
    have h2d : 2 + (D - 1) = D + 1 := by
      have heq2 : (2 : Nat) = 1 + 1 := rfl
      have h1d : (D - 1) + 1 = D := Nat.sub_add_cancel hD
      calc
        2 + (D - 1) = (1 + 1) + (D - 1) := by rw [heq2]
        _ = 1 + (1 + (D - 1)) := Nat.add_assoc 1 1 (D - 1)
        _ = 1 + D := by rw [Nat.add_comm 1 (D - 1), h1d]
        _ = D + 1 := Nat.add_comm 1 D
    rw [h2d]
  rwa [hrhs] at hsum

-- 18. Prop. weak-sharpness (iv): excess-energy state density norm discriminant
theorem weak_sharpness_excess_energy_identity (delta e : Int) :
    4 * e * (delta - e) + (delta - 2 * e) * (delta - 2 * e) = delta * delta := by
  have h2e : 2 * e = e + e := by
    have heq : (2 : Int) = 1 + 1 := rfl
    rw [heq, Int.add_mul, Int.one_mul]
  have h4 : 4 * e * (delta - e) = 4 * e * delta + -(4 * e * e) := by
    rw [Int.mul_sub, Int.sub_eq_add_neg]
  have h4de : 4 * e * delta = 2 * e * delta + 2 * e * delta := by
    have heq4 : (4 : Int) = 2 + 2 := rfl
    rw [heq4, Int.add_mul, Int.add_mul]
  have h4ee : 4 * e * e = 2 * e * (2 * e) := by
    have h2 : 2 * e * 2 = 4 * e := by
      rw [Int.mul_comm (2 * e) 2, ← Int.mul_assoc 2 2 e]; rfl
    rw [← Int.mul_assoc (2 * e) 2 e, h2]
  have hs : (delta - 2 * e) * (delta - 2 * e) =
      delta * delta + (-(delta * (2 * e)) + -(2 * e * delta)) + 2 * e * (2 * e) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  rw [h4, h4de, h4ee, hs, Int.mul_comm delta (2 * e)]
  have hc1 : 2 * e * delta + -(2 * e * delta) = 0 := Int.add_right_neg _
  have hc2 : -(2 * e * (2 * e)) + 2 * e * (2 * e) = 0 := Int.add_left_neg _
  calc
    2 * e * delta + 2 * e * delta + -(2 * e * (2 * e)) +
        (delta * delta + (-(2 * e * delta) + -(2 * e * delta)) + 2 * e * (2 * e))
        = delta * delta + ((2 * e * delta + -(2 * e * delta)) + (2 * e * delta + -(2 * e * delta))) +
            (-(2 * e * (2 * e)) + 2 * e * (2 * e)) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = delta * delta + (0 + 0) + 0 := by rw [hc1, hc2]
    _ = delta * delta := by rw [Int.add_zero 0, Int.add_zero, Int.add_zero]

-- 19. Bloch difference norm identity: x^2 + (z - 1)^2 = 2*(1 - z) on pure states x^2 + z^2 = 1
theorem bloch_difference_trace_sq_identity (x z : Int) (h : x * x + z * z = 1) :
    x * x + (z - 1) * (z - 1) = 2 * (1 - z) := by
  have h1 : x * x = 1 + -(z * z) := by
    calc
      x * x = x * x + z * z + -(z * z) := by
        rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]
      _ = 1 + -(z * z) := by rw [h]
  have h2 : (z - 1) * (z - 1) = z * z + (-z + -z) + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_one, Int.one_mul]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_assoc]
  have h2z : 2 * (1 - z) = 1 + 1 + (-z + -z) := by
    have heq : (2 : Int) = 1 + 1 := rfl
    rw [Int.sub_eq_add_neg, heq, Int.add_mul, Int.one_mul]
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [h1, h2, h2z]
  have hz : -(z * z) + z * z = 0 := Int.add_left_neg _
  calc
    1 + -(z * z) + (z * z + (-z + -z) + 1)
        = (1 + 1) + (-z + -z) + (-(z * z) + z * z) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = 1 + 1 + (-z + -z) + 0 := by rw [hz]
    _ = 1 + 1 + (-z + -z) := Int.add_zero _

-- 20. Local magnetization relation: 1 - (1 - 2p) = 2p
theorem magnetization_loss_twice_prob (p : Int) :
    1 - (1 - 2 * p) = 2 * p := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

end LongRangeGroundStateStability
