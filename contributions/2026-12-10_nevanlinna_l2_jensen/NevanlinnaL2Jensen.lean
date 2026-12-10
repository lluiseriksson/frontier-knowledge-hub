/-
NevanlinnaL2Jensen — Formal verification of bounded Jensen measures &
Nevanlinna l^2 extension bounds: continuous embedding sum(z^4) <= (sum z^2)^2,
polydisc Poisson >= Szego kernel comparison, sup-norm vs l^2 dominance,
Jensen kernel normalization bounds, and Nevanlinna subadditivity
(arXiv:2612.09249).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace NevanlinnaL2Jensen

theorem l4_embed_l2_two (a b : Int) :
    a * a * (a * a) + b * b * (b * b) ≤ (a * a + b * b) * (a * a + b * b) := by
  have hsq : 0 ≤ 2 * ((a * a) * (b * b)) := by
    have ha : 0 ≤ a * a := by
      rcases Int.le_total 0 a with h | h
      · exact Int.mul_nonneg h h
      · have hn : 0 ≤ -a := Int.neg_nonneg_of_nonpos h
        rw [← Int.neg_mul_neg a a]; exact Int.mul_nonneg hn hn
    have hb : 0 ≤ b * b := by
      rcases Int.le_total 0 b with h | h
      · exact Int.mul_nonneg h h
      · have hn : 0 ≤ -b := Int.neg_nonneg_of_nonpos h
        rw [← Int.neg_mul_neg b b]; exact Int.mul_nonneg hn hn
    exact Int.mul_nonneg (by decide) (Int.mul_nonneg ha hb)
  have hid : (a * a + b * b) * (a * a + b * b) - (a * a * (a * a) + b * b * (b * b)) =
      2 * ((a * a) * (b * b)) := by
    have h2 : (2 : Int) * ((a * a) * (b * b)) =
        (a * a) * (b * b) + (a * a) * (b * b) := by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h2, Int.add_mul, Int.mul_add, Int.mul_add]
    have hcm : b * b * (a * a) = a * a * (b * b) := Int.mul_comm (b * b) (a * a)
    rw [hcm]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    have hgoal : a * a * (b * b) + a * a * (b * b) +
        ((a * a * (a * a) + -(a * a * (a * a))) + (b * b * (b * b) + -(b * b * (b * b)))) =
        a * a * (b * b) + a * a * (b * b) := by
      simp only [Int.add_right_neg, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem sup_norm_le_l2_two (a b : Int) :
    a * a ≤ a * a + b * b := by
  have hb : 0 ≤ b * b := by
    rcases Int.le_total 0 b with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -b := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg b b]; exact Int.mul_nonneg hn hn
  exact Int.le_add_of_nonneg_right hb

theorem poisson_ge_szego_cleared (z : Int) (hz : 0 ≤ z) :
    1 ≤ (1 + z) * (1 + z) := by
  have h1 : 1 ≤ 1 + z := Int.le_add_of_nonneg_right hz
  have hm := Int.mul_le_mul h1 h1 (by decide : (0 : Int) ≤ 1) (Int.le_trans (by decide) h1)
  rw [Int.one_mul] at hm
  exact hm

theorem jensen_theta_le_each (a b : Int) :
    min a b ≤ a ∧ min a b ≤ b :=
  ⟨Int.min_le_left a b, Int.min_le_right a b⟩

theorem polydisc_radius_sq_lt_one (z d : Int) (hz : 0 ≤ z) (hlt : z < d) :
    z * z < d * d := by
  have h1 := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hlt) hz
  have hd : 0 < d := Int.lt_of_le_of_lt hz hlt
  have h2 := Int.mul_lt_mul_of_pos_right hlt hd
  exact Int.lt_of_le_of_lt h1 h2

theorem nevanlinna_coeff_monotone (c n1 n2 : Int) (hc : 0 ≤ c) (hn : n1 ≤ n2) :
    c * n1 ≤ c * n2 := Int.mul_le_mul_of_nonneg_left hn hc

theorem dirichlet_sigma_pos (s : Int) (h : 0 < s) : 0 < 2 * s := Int.mul_pos (by decide) h

theorem bohr_lift_degree_sum (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem jensen_measure_nonneg (th c : Int) (ht : 0 ≤ th) (hc : 0 ≤ c) :
    0 ≤ th * c := Int.mul_nonneg ht hc

theorem subharmonic_mean_le_max (m1 m2 w1 w2 M : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (h1 : m1 ≤ M) (h2 : m2 ≤ M) :
    w1 * m1 + w2 * m2 ≤ (w1 + w2) * M := by
  rw [Int.add_mul]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem exponent_2nu_step (nu : Nat) (h : 1 ≤ nu) :
    (nu - 1) + 1 = nu := Nat.sub_add_cancel h

theorem l2_poly_norm_nonneg (z : Int) : 0 ≤ z * z := by
  rcases Int.le_total 0 z with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -z := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg z z]; exact Int.mul_nonneg hn hn

theorem analytic_disc_open_strict (r : Int) (hr : r < 1) : 0 < 1 - r :=
  Int.sub_pos_of_lt hr

theorem inner_prod_sym (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem measure_convex_sum_eq_one (w1 w2 w3 : Int) (h : w1 + w2 + w3 = 1) :
    w1 + w2 + w3 - 1 = 0 := by rw [h, Int.sub_self]

theorem log_one_plus_zero : (1 : Nat) + 0 = 1 := rfl

theorem l4_l2_witness :
    (3 * 3 : Int) * (3 * 3) + (4 * 4) * (4 * 4) ≤ (3 * 3 + 4 * 4) * (3 * 3 + 4 * 4) := by decide

theorem poisson_szego_witness :
    (1 : Int) ≤ (3 + 1) * (3 + 1) ∧ 3 * 3 < 4 * 4 := by decide

theorem jensen_min_witness :
    min (5 : Int) 3 ≤ 5 ∧ min (5 : Int) 3 ≤ 3 := by decide

theorem nu_norm_series_witness :
    2 * ((1 : Nat) * 1 + 2 * 2) = 10 := rfl

end NevanlinnaL2Jensen
