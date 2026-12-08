namespace UltraparabolicGehringIntegrability

/-- Numerator of kinetic Poincare exponent `(2Q + 4) / (Q + 4)`. -/
def kinExpNum (Q : Int) : Int := 2 * Q + 4

/-- Denominator of kinetic Poincare exponent `(2Q + 4) / (Q + 4)`. -/
def kinExpDen (Q : Int) : Int := Q + 4

/-- Structural gap `Delta - 2 * c^2`. -/
def structGap (Delta c : Int) : Int := Delta - 2 * (c * c)

theorem kinExpDen_pos {Q : Int} (hQ : 0 <= Q) : 0 < kinExpDen Q := by
  dsimp [kinExpDen]
  exact Int.add_pos_of_nonneg_of_pos hQ (by decide)

theorem kinExp_gt_one {Q : Int} (hQ : 0 < Q) : kinExpDen Q < kinExpNum Q := by
  dsimp [kinExpNum, kinExpDen]
  rw [Int.two_mul Q, Int.add_assoc Q Q 4, Int.add_comm Q (Q + 4)]
  have h := Int.add_lt_add_left hQ (Q + 4)
  rw [Int.add_zero] at h
  exact h

theorem kinExp_lt_two (Q : Int) : kinExpNum Q < 2 * kinExpDen Q := by
  dsimp [kinExpNum, kinExpDen]
  rw [Int.mul_add 2 Q 4]
  have hlt : (4 : Int) < 2 * 4 := by decide
  exact Int.add_lt_add_left hlt (2 * Q)

theorem kinExp_complement_identity (Q : Int) : 2 * kinExpDen Q - kinExpNum Q = 4 := by
  dsimp [kinExpNum, kinExpDen]
  rw [Int.mul_add 2 Q 4]
  have h24 : (2 : Int) * 4 = 8 := by decide
  rw [h24]
  have h44 : (8 : Int) = 4 + 4 := rfl
  rw [h44, ← Int.add_assoc (2 * Q) 4 4, Int.add_comm (2 * Q + 4) 4, Int.add_sub_cancel]

theorem kinExp_strictly_increasing {q1 q2 : Int} (h : q1 < q2) :
    kinExpNum q1 * kinExpDen q2 < kinExpNum q2 * kinExpDen q1 := by
  dsimp [kinExpNum, kinExpDen]
  rw [Int.add_mul (2 * q1) 4 (q2 + 4), Int.mul_add (2 * q1) q2 4, Int.mul_add 4 q2 4]
  rw [Int.add_mul (2 * q2) 4 (q1 + 4), Int.mul_add (2 * q2) q1 4, Int.mul_add 4 q1 4]
  have hq12 : (2 * q1) * q2 = (2 * q2) * q1 := by
    rw [Int.mul_assoc 2 q1 q2, Int.mul_comm q1 q2, ← Int.mul_assoc 2 q2 q1]
  have h8q1 : (2 * q1) * 4 = 8 * q1 := by
    rw [Int.mul_comm (2 * q1) 4, ← Int.mul_assoc 4 2 q1]
    rfl
  have h8q2 : (2 * q2) * 4 = 8 * q2 := by
    rw [Int.mul_comm (2 * q2) 4, ← Int.mul_assoc 4 2 q2]
    rfl
  rw [hq12, h8q1, h8q2]
  have swap2 : forall a b c d : Int, (a + b) + (c + d) = (a + c) + (b + d) := by
    intro a b c d
    rw [Int.add_assoc a b (c + d), ← Int.add_assoc b c d, Int.add_comm b c]
    rw [Int.add_assoc c b d, ← Int.add_assoc a c (b + d)]
  rw [Int.add_comm (4 * q2) (4 * 4), Int.add_comm (4 * q1) (4 * 4)]
  rw [swap2 ((2 * q2) * q1) (8 * q1) (4 * 4) (4 * q2)]
  rw [swap2 ((2 * q2) * q1) (8 * q2) (4 * 4) (4 * q1)]
  rw [Int.add_comm (8 * q1) (4 * q2), Int.add_comm (8 * q2) (4 * q1)]
  have hmid : 4 * q2 + 8 * q1 < 4 * q1 + 8 * q2 := by
    have h4 : 0 < 4 * (q2 - q1) := Int.mul_pos (by decide) (Int.sub_pos.mpr h)
    rw [Int.mul_sub 4 q2 q1] at h4
    have hadd := Int.add_lt_add_right (Int.sub_pos.mp h4) (4 * q2 + 4 * q1)
    have hL : 4 * q1 + (4 * q2 + 4 * q1) = 4 * q2 + 8 * q1 := by
      rw [Int.add_comm (4 * q2) (4 * q1), ← Int.add_assoc (4 * q1) (4 * q1) (4 * q2)]
      have h8 : 4 * q1 + 4 * q1 = 8 * q1 := by
        rw [← Int.add_mul 4 4 q1]
        rfl
      rw [h8, Int.add_comm (8 * q1) (4 * q2)]
    have hR : 4 * q2 + (4 * q2 + 4 * q1) = 4 * q1 + 8 * q2 := by
      rw [← Int.add_assoc (4 * q2) (4 * q2) (4 * q1)]
      have h8 : 4 * q2 + 4 * q2 = 8 * q2 := by
        rw [← Int.add_mul 4 4 q2]
        rfl
      rw [h8, Int.add_comm (8 * q2) (4 * q1)]
    rw [hL, hR] at hadd
    exact hadd
  exact Int.add_lt_add_left hmid ((2 * q2) * q1 + 4 * 4)

theorem caccioppoli_prefactor_pos : (0 : Int) < 13 := by
  decide

theorem caccioppoli_term_nonneg {C1 Lam g rho : Int} (hC : 0 <= C1) (hL : 0 <= Lam)
    (hg : 0 < g) (hr : 0 < rho) :
    0 <= 13 * (C1 * Lam + rho * g) :=
  Int.mul_nonneg (by decide) (Int.add_nonneg (Int.mul_nonneg hC hL) (Int.mul_nonneg (Int.le_of_lt hr) (Int.le_of_lt hg)))

theorem vitali_enlargement_gt_one {r : Int} (hr : 0 < r) : r < 5 * r := by
  have h := Int.mul_lt_mul_of_pos_right (by decide : (1 : Int) < 5) hr
  rw [Int.one_mul] at h
  exact h

theorem vitali_dilation_additive (r1 r2 : Int) : 5 * r1 + 5 * r2 = 5 * (r1 + r2) :=
  (Int.mul_add 5 r1 r2).symm

theorem structGap_pos {Delta c : Int} (h : 2 * (c * c) < Delta) : 0 < structGap Delta c := by
  dsimp [structGap]
  exact Int.sub_pos.mpr h

theorem subcylinder_radius_gap {r rho : Int} (h : rho < r) : 0 < r - rho :=
  Int.sub_pos.mpr h

theorem quarter_subcylinder_margin {R : Int} (_hR : 0 < R) : 4 * R <= 4 * R := Int.le_refl _

theorem gehring_exponent_chain {p q sig : Int} (h1 : p < q) (h2 : q < sig) : p < sig :=
  Int.lt_trans h1 h2

theorem sobolev_exponents_pos {m : Int} (hm : 0 < m) : 0 < 2 * m :=
  Int.mul_pos (by decide) hm

theorem lambda_fourth_power_nonneg (Lam : Int) : 0 <= (Lam * Lam) * (Lam * Lam) := by
  cases Int.le_total 0 Lam with
  | inl hp =>
    have hs := Int.mul_nonneg hp hp
    exact Int.mul_nonneg hs hs
  | inr hn =>
    have h0 : 0 <= -Lam := Int.neg_nonneg.mpr hn
    have hs : 0 <= Lam * Lam := by
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
    exact Int.mul_nonneg hs hs

theorem caccioppoli_gamma_gt_one {gam : Int} (h : 1 < gam) : 0 < gam - 1 :=
  Int.sub_pos.mpr h

theorem sobolev_cone_ratio {rho r : Int} (hrho : 0 <= rho) (hr : rho < r) :
    0 <= rho /\ 0 < r - rho := ⟨hrho, Int.sub_pos.mpr hr⟩

theorem ultraparabolic_q_at_zero : kinExpNum 0 = 4 /\ kinExpDen 0 = 4 := by
  decide

theorem ultraparabolic_q_at_one : kinExpNum 1 = 6 /\ kinExpDen 1 = 5 := by
  decide

theorem reverse_holder_slack_pos {theta : Int} (ht : theta < 1) : 0 < 1 - theta :=
  Int.sub_pos.mpr ht

end UltraparabolicGehringIntegrability
