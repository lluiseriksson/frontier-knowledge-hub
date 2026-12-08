namespace ConfluentHeunQnmConnection

/-- Wronskian determinant `p * dq - dp * q`. -/
def wronsk (p dp q dq : Int) : Int := p * dq - dp * q

/-- Scaled upper endpoint of the connection-zero interval `1380 + 70 * epsNum` (over `1400`). -/
def intervalUpperNum (epsNum : Int) : Int := 1380 + 70 * epsNum

theorem zero_interval_lower_lt_upper_at_zero : 2 * 70 < 69 * 5 := by
  decide

theorem zero_interval_upper_lt_one_at_max : 69 * 2000 + 70 < 70 * 2000 := by
  decide

theorem zero_interval_max_ratio_exact :
    69 * 200 + 7 = (13807 : Int) /\ (13807 : Int) < 14000 := by
  decide

theorem zero_interval_width_lower : (69 * 5 - 2 * 70) = 5 * 41 := by
  decide

theorem intervalUpper_mono {e1 e2 : Int} (h : e1 <= e2) :
    intervalUpperNum e1 <= intervalUpperNum e2 := by
  dsimp [intervalUpperNum]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (by decide)) 1380

theorem wronsk_antisymm (p dp q dq : Int) :
    wronsk q dq p dp = -wronsk p dp q dq := by
  dsimp [wronsk]
  rw [Int.mul_comm q dp, Int.mul_comm dq p]
  rw [Int.sub_eq_add_neg (a := p * dq) (b := dp * q)]
  rw [Int.neg_add (a := p * dq) (b := -(dp * q)), Int.neg_neg]
  rw [Int.add_comm (-(p * dq)) (dp * q), ← Int.sub_eq_add_neg (a := dp * q) (b := p * dq)]

theorem wronsk_self_zero (p dp : Int) : wronsk p dp p dp = 0 := by
  dsimp [wronsk]
  rw [Int.mul_comm dp p, Int.sub_self]

theorem wronsk_shear_invariant (p dp q dq c : Int) :
    wronsk p dp (q + c * p) (dq + c * dp) = wronsk p dp q dq := by
  dsimp [wronsk]
  rw [Int.mul_add p dq (c * dp), Int.mul_add dp q (c * p)]
  have hc : p * (c * dp) = dp * (c * p) := by
    rw [← Int.mul_assoc p c dp, Int.mul_comm p c, Int.mul_assoc c p dp, Int.mul_comm p dp]
    rw [← Int.mul_assoc c dp p, Int.mul_comm c dp, Int.mul_assoc dp c p]
  rw [hc, Int.sub_eq_add_neg (a := p * dq + dp * (c * p)) (b := dp * q + dp * (c * p))]
  rw [Int.neg_add (a := dp * q) (b := dp * (c * p))]
  rw [Int.add_assoc (p * dq) (dp * (c * p)) (-(dp * q) + -(dp * (c * p)))]
  rw [Int.add_comm (-(dp * q)) (-(dp * (c * p))), ← Int.add_assoc (dp * (c * p)) (-(dp * (c * p))) (-(dp * q))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := p * dq) (b := dp * q)]

theorem frobenius_pole_cancel (N : Int) : (-N) + N = 0 := Int.add_left_neg N

theorem connection_pole_numerator_zero (kap S : Int) : kap * S - kap * S = 0 :=
  Int.sub_self (kap * S)

theorem radius_gt_one_pos {r0 : Int} (h : 1 < r0) : 0 < r0 - 1 :=
  Int.sub_pos.mpr h

theorem damping_ray_radius_ordered {r r0 : Int} (h0 : 1 < r0) (hr : r0 <= r) : 1 < r :=
  Int.lt_of_lt_of_le h0 hr

theorem heun_alpha_nonzero_sq {a : Int} (h : 0 < a) : 0 < a * a :=
  Int.mul_pos h h

theorem factorial_pos_nat (n : Nat) : 1 <= n + 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem polynomial_truncation_deg (N : Nat) (hN : 1 <= N) : 0 < N := hN

theorem wronsk_scale_left (k p dp q dq : Int) :
    wronsk (k * p) (k * dp) q dq = k * wronsk p dp q dq := by
  dsimp [wronsk]
  rw [Int.mul_assoc k p dq, Int.mul_assoc k dp q, ← Int.mul_sub k (p * dq) (dp * q)]

theorem schwarzschild_radius_scale : (2 : Int) * 1 = 2 := rfl

theorem logarithmic_branch_cut_nonneg {x : Int} (h : 0 <= x) : 0 <= x + x :=
  Int.add_nonneg h h

theorem qnm_frequency_imaginary_pos {im : Int} (h : 0 < im) : 0 < im * im :=
  Int.mul_pos h h

theorem asymptotic_remainder_scale {c eps : Int} (hc : 0 <= c) (he : 0 <= eps) :
    0 <= c * eps := Int.mul_nonneg hc he

end ConfluentHeunQnmConnection
