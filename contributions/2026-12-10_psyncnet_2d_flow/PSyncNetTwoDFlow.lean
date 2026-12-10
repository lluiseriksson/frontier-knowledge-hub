/-
PSyncNetTwoDFlow — Formal verification of Corey two-phase permeability laws:
saturation complementarity S_w + S_o = P, quadratic/cubic Corey monotonicity,
boundary zeros, rollout L2 loss nonnegativity, and exact 4-point Parseval DFT
energy conservation (arXiv:2612.09346).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PSyncNetTwoDFlow

def coreyWaterQuad (k0 s : Nat) : Nat := k0 * (s * s)

def coreyOilQuad (k0 P s : Nat) : Nat := k0 * ((P - s) * (P - s))

theorem sat_complement_sum (P s : Nat) (hs : s ≤ P) :
    s + (P - s) = P := Nat.add_sub_of_le hs

theorem sat_oil_le_P (P s : Nat) : P - s ≤ P := Nat.sub_le P s

theorem corey_water_zero (k0 : Nat) : coreyWaterQuad k0 0 = 0 := rfl

theorem corey_water_at_P (k0 P : Nat) : coreyWaterQuad k0 P = k0 * (P * P) := rfl

theorem corey_oil_endpoint (k0 P : Nat) : coreyOilQuad k0 P P = 0 := by
  dsimp [coreyOilQuad]
  rw [Nat.sub_self]
  rfl

theorem corey_oil_at_zero (k0 P : Nat) : coreyOilQuad k0 P 0 = k0 * (P * P) := rfl

theorem corey_water_monotone (k0 s1 s2 : Nat) (hs : s1 ≤ s2) :
    coreyWaterQuad k0 s1 ≤ coreyWaterQuad k0 s2 := by
  dsimp [coreyWaterQuad]
  exact Nat.mul_le_mul_left k0 (Nat.mul_le_mul hs hs)

theorem corey_oil_antitone (k0 P s1 s2 : Nat) (hs : s1 ≤ s2) :
    coreyOilQuad k0 P s2 ≤ coreyOilQuad k0 P s1 := by
  dsimp [coreyOilQuad]
  have hsub : P - s2 ≤ P - s1 := Nat.sub_le_sub_left hs P
  exact Nat.mul_le_mul_left k0 (Nat.mul_le_mul hsub hsub)

theorem corey_water_upper (k0 P s : Nat) (hs : s ≤ P) :
    coreyWaterQuad k0 s ≤ coreyWaterQuad k0 P :=
  corey_water_monotone k0 s P hs

theorem corey_oil_upper (k0 P s : Nat) :
    coreyOilQuad k0 P s ≤ k0 * (P * P) := by
  rw [← corey_oil_at_zero k0 P]
  exact corey_oil_antitone k0 P 0 s (Nat.zero_le s)

theorem corey_cubic_monotone (s1 s2 : Nat) (hs : s1 ≤ s2) :
    s1 * s1 * s1 ≤ s2 * s2 * s2 :=
  Nat.mul_le_mul (Nat.mul_le_mul hs hs) hs

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem rollout_loss_two_nonneg (p1 t1 p2 t2 : Int) :
    0 ≤ (p1 - t1) * (p1 - t1) + (p2 - t2) * (p2 - t2) :=
  Int.add_nonneg (int_sq_nonneg _) (int_sq_nonneg _)

theorem rollout_loss_exact_zero (t1 t2 : Int) :
    (t1 - t1) * (t1 - t1) + (t2 - t2) * (t2 - t2) = 0 := by
  simp only [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem rollout_loss_sym (p t : Int) :
    (p - t) * (p - t) = (t - p) * (t - p) := by
  have hn : t - p = -(p - t) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm t (-p)
  rw [hn, Int.neg_mul_neg]

theorem fno_residual_linear_add (w x1 x2 : Int) :
    w * (x1 + x2) = w * x1 + w * x2 := Int.mul_add w x1 x2

theorem dft4_parseval_exact (x0 x1 x2 x3 : Int) :
    (x0 + x1 + x2 + x3) * (x0 + x1 + x2 + x3) +
      ((x0 - x2) * (x0 - x2) + (x3 - x1) * (x3 - x1)) +
      (x0 - x1 + x2 - x3) * (x0 - x1 + x2 - x3) +
      ((x0 - x2) * (x0 - x2) + (x1 - x3) * (x1 - x3)) =
    4 * (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3) := by
  have h4 : ∀ a : Int, 4 * a = a + a + a + a := fun a => by
    have : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [this, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul]
  have h2x02 : (x0 + x2) * (x0 + x2) + (x0 - x2) * (x0 - x2) =
      (x0 * x0 + x0 * x0) + (x2 * x2 + x2 * x2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hgoal : (x0 * x0 + x0 * x0) + (x2 * x2 + x2 * x2) +
        ((x0 * x2 + -(x0 * x2)) + (x2 * x0 + -(x2 * x0))) =
        (x0 * x0 + x0 * x0) + (x2 * x2 + x2 * x2) := by
      rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  have h2x13 : (x1 + x3) * (x1 + x3) + (x1 - x3) * (x1 - x3) =
      (x1 * x1 + x1 * x1) + (x3 * x3 + x3 * x3) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hgoal : (x1 * x1 + x1 * x1) + (x3 * x3 + x3 * x3) +
        ((x1 * x3 + -(x1 * x3)) + (x3 * x1 + -(x3 * x1))) =
        (x1 * x1 + x1 * x1) + (x3 * x3 + x3 * x3) := by
      rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  have hsum : (x0 + x1 + x2 + x3) * (x0 + x1 + x2 + x3) + (x0 - x1 + x2 - x3) * (x0 - x1 + x2 - x3) =
      2 * ((x0 + x2) * (x0 + x2)) + 2 * ((x1 + x3) * (x1 + x3)) := by
    have p1 : x0 + x1 + x2 + x3 = (x0 + x2) + (x1 + x3) := by ac_rfl
    have p2 : x0 - x1 + x2 - x3 = (x0 + x2) - (x1 + x3) := by
      simp only [Int.sub_eq_add_neg, Int.neg_add]
      ac_rfl
    rw [p1, p2]
    have h2ab : ∀ u v : Int, (u + v) * (u + v) + (u - v) * (u - v) = (u * u + u * u) + (v * v + v * v) := by
      intro u v
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
        Int.neg_mul, Int.mul_neg]
      have hgoal : (u * u + u * u) + (v * v + v * v) +
          ((u * v + -(u * v)) + (v * u + -(v * u))) =
          (u * u + u * u) + (v * v + v * v) := by
        rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
      rw [← hgoal]
      ac_rfl
    rw [h2ab]
    have h2d : ∀ z : Int, 2 * z = z + z := fun z => by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h2d, h2d]
  have htwo13 : (x3 - x1) * (x3 - x1) = (x1 - x3) * (x1 - x3) := rollout_loss_sym x3 x1
  rw [htwo13]
  have hre : (x0 + x1 + x2 + x3) * (x0 + x1 + x2 + x3) +
      ((x0 - x2) * (x0 - x2) + (x1 - x3) * (x1 - x3)) +
      (x0 - x1 + x2 - x3) * (x0 - x1 + x2 - x3) +
      ((x0 - x2) * (x0 - x2) + (x1 - x3) * (x1 - x3)) =
      ((x0 + x1 + x2 + x3) * (x0 + x1 + x2 + x3) + (x0 - x1 + x2 - x3) * (x0 - x1 + x2 - x3)) +
        ((x0 - x2) * (x0 - x2) + (x0 - x2) * (x0 - x2)) +
        ((x1 - x3) * (x1 - x3) + (x1 - x3) * (x1 - x3)) := by ac_rfl
  rw [hre, hsum]
  have h2d : ∀ z : Int, 2 * z = z + z := fun z => by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2d ((x0 + x2) * (x0 + x2)), h2d ((x1 + x3) * (x1 + x3))]
  have hpair : (x0 + x2) * (x0 + x2) + (x0 + x2) * (x0 + x2) +
        ((x1 + x3) * (x1 + x3) + (x1 + x3) * (x1 + x3)) +
        ((x0 - x2) * (x0 - x2) + (x0 - x2) * (x0 - x2)) +
        ((x1 - x3) * (x1 - x3) + (x1 - x3) * (x1 - x3)) =
      ((x0 + x2) * (x0 + x2) + (x0 - x2) * (x0 - x2)) +
        ((x0 + x2) * (x0 + x2) + (x0 - x2) * (x0 - x2)) +
        ((x1 + x3) * (x1 + x3) + (x1 - x3) * (x1 - x3)) +
        ((x1 + x3) * (x1 + x3) + (x1 - x3) * (x1 - x3)) := by ac_rfl
  rw [hpair, h2x02, h2x13, Int.mul_add, Int.mul_add, Int.mul_add, h4, h4, h4, h4]
  ac_rfl

theorem token_proj_shift (w f p1 p2 : Int) :
    (w * f + p1) + (w * f + p2) = 2 * (w * f) + (p1 + p2) := by
  have : (2 : Int) = 1 + 1 := rfl
  rw [this, Int.add_mul, Int.one_mul]
  ac_rfl

theorem mobility_sum_pos_witness :
    0 < coreyWaterQuad 4 3 + coreyOilQuad 9 5 3 := by decide

theorem parseval_witness_1234 :
    (1 + 2 + 3 + 4 : Int) * (1 + 2 + 3 + 4) + ((1 - 3) * (1 - 3) + (4 - 2) * (4 - 2)) +
      (1 - 2 + 3 - 4) * (1 - 2 + 3 - 4) + ((1 - 3) * (1 - 3) + (2 - 4) * (2 - 4)) =
    4 * (1 * 1 + 2 * 2 + 3 * 3 + 4 * 4) := by decide

end PSyncNetTwoDFlow
