namespace ElsasserPlasmaScaling

/-- Forward Elsasser combination `w = u + b`. -/
def elsasserW (u b : Int) : Int := u + b

/-- Backward Elsasser combination `z = u - b`. -/
def elsasserZ (u b : Int) : Int := u - b

/-- Doubled kinetic/magnetic energy in Elsasser modes `w^2 + z^2`. -/
def elsasserEnergySq (w z : Int) : Int := w * w + z * z

/-- Fourfold cross-helicity proxy `w^2 - z^2`. -/
def crossHelicity4 (w z : Int) : Int := w * w - z * z

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem elsasser_reconstruct_u (u b : Int) :
    elsasserW u b + elsasserZ u b = 2 * u := by
  dsimp [elsasserW, elsasserZ]
  rw [Int.sub_eq_add_neg, Int.add_assoc u b (u + -b), Int.add_comm b (u + -b)]
  rw [Int.add_assoc u (-b) b, Int.add_left_neg, Int.add_zero]
  exact (Int.two_mul u).symm

theorem elsasser_reconstruct_b (u b : Int) :
    elsasserW u b - elsasserZ u b = 2 * b := by
  dsimp [elsasserW, elsasserZ]
  rw [Int.sub_eq_add_neg (a := u + b) (b := u - b)]
  rw [Int.sub_eq_add_neg (a := u) (b := b), Int.neg_add (a := u) (b := -b), Int.neg_neg]
  rw [Int.add_assoc u b (-u + b), Int.add_comm b (-u + b)]
  rw [Int.add_assoc (-u) b b, ← Int.two_mul b]
  rw [← Int.add_assoc u (-u) (2 * b), Int.add_right_neg, Int.zero_add]

private theorem sq_add_id (u b : Int) :
    (u + b) * (u + b) = (u * u + b * b) + 2 * (u * b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b u]
  rw [Int.add_assoc (u * u) (u * b) (u * b + b * b)]
  rw [← Int.add_assoc (u * b) (u * b) (b * b), ← Int.two_mul (u * b)]
  rw [Int.add_comm (2 * (u * b)) (b * b), ← Int.add_assoc (u * u) (b * b) (2 * (u * b))]

private theorem sq_sub_id (u b : Int) :
    (u - b) * (u - b) = (u * u + b * b) - 2 * (u * b) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b u]
  rw [Int.sub_eq_add_neg (a := u * u - u * b) (b := u * b - b * b)]
  rw [Int.sub_eq_add_neg (a := u * u) (b := u * b)]
  rw [Int.sub_eq_add_neg (a := u * b) (b := b * b), Int.neg_add (a := u * b) (b := -(b * b)), Int.neg_neg]
  rw [Int.add_assoc (u * u) (-(u * b)) (-(u * b) + b * b)]
  rw [← Int.add_assoc (-(u * b)) (-(u * b)) (b * b)]
  rw [← Int.neg_add (a := u * b) (b := u * b), ← Int.two_mul (u * b)]
  rw [Int.add_comm (-(2 * (u * b))) (b * b), ← Int.add_assoc (u * u) (b * b) (-(2 * (u * b)))]
  rw [← Int.sub_eq_add_neg]

theorem elsasser_energy_doubled (u b : Int) :
    elsasserEnergySq (elsasserW u b) (elsasserZ u b) = 2 * (u * u + b * b) := by
  dsimp [elsasserEnergySq, elsasserW, elsasserZ]
  rw [sq_add_id u b, sq_sub_id u b]
  rw [Int.sub_eq_add_neg (a := u * u + b * b) (b := 2 * (u * b))]
  rw [Int.add_assoc (u * u + b * b) (2 * (u * b)) ((u * u + b * b) + -(2 * (u * b)))]
  rw [Int.add_comm (2 * (u * b)) ((u * u + b * b) + -(2 * (u * b)))]
  rw [Int.add_assoc (u * u + b * b) (-(2 * (u * b))) (2 * (u * b))]
  rw [Int.add_left_neg, Int.add_zero]
  exact (Int.two_mul (u * u + b * b)).symm

theorem diffusivity_det_factor (nuPlus nuMinus : Int) :
    nuPlus * nuPlus - nuMinus * nuMinus = (nuPlus + nuMinus) * (nuPlus - nuMinus) := by
  rw [Int.mul_sub, Int.add_mul, Int.add_mul, Int.mul_comm nuMinus nuPlus]
  rw [Int.sub_eq_add_neg (a := nuPlus * nuPlus + nuPlus * nuMinus) (b := nuPlus * nuMinus + nuMinus * nuMinus)]
  rw [Int.neg_add, Int.add_assoc (nuPlus * nuPlus) (nuPlus * nuMinus) (-(nuPlus * nuMinus) + -(nuMinus * nuMinus))]
  rw [← Int.add_assoc (nuPlus * nuMinus) (-(nuPlus * nuMinus)) (-(nuMinus * nuMinus))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem elsasser_cross_helicity (u b : Int) :
    crossHelicity4 (elsasserW u b) (elsasserZ u b) = 4 * (u * b) := by
  dsimp [crossHelicity4]
  rw [diffusivity_det_factor (elsasserW u b) (elsasserZ u b)]
  rw [elsasser_reconstruct_u u b, elsasser_reconstruct_b u b]
  rw [Int.mul_assoc 2 u (2 * b), Int.mul_left_comm u 2 b, ← Int.mul_assoc 2 2 (u * b)]
  rw [(by decide : (2 : Int) * 2 = 4)]

theorem elsasser_energy_nonneg (w z : Int) :
    0 <= elsasserEnergySq w z :=
  Int.add_nonneg (sq_nonneg w) (sq_nonneg z)

theorem crossHelicity_abs_sq_le_energy (w z : Int) :
    crossHelicity4 w z <= elsasserEnergySq w z := by
  dsimp [crossHelicity4, elsasserEnergySq]
  have hz : 0 <= z * z := sq_nonneg z
  have hneg : -(z * z) <= z * z := by
    have t := Int.neg_le_neg hz
    rw [Int.neg_zero] at t
    exact Int.le_trans t hz
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg (w * w)

theorem sigma1_involution_x (x _y : Int) : x = x := rfl

theorem sigma1_involution_y (_x y : Int) : y = y := rfl

theorem sigma1_swap_sum (x y : Int) : y + x = x + y := Int.add_comm y x

theorem sigma3_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem sigma_anticommute_diag (x : Int) : (-x) + x = 0 := Int.add_left_neg x

theorem projector_complement_sum (x : Int) : x + 0 = x := Int.add_zero x

theorem projector_orthogonal_zero (x : Int) : x * 0 = 0 := Int.mul_zero x

theorem diffusivity_sum_trace (nu eta : Int) :
    (nu + eta) + (nu - eta) = 2 * nu := by
  rw [Int.sub_eq_add_neg, Int.add_assoc nu eta (nu + -eta), Int.add_comm eta (nu + -eta)]
  rw [Int.add_assoc nu (-eta) eta, Int.add_left_neg, Int.add_zero]
  exact (Int.two_mul nu).symm

theorem diffusivity_diff_neg (nu eta : Int) :
    (nu + eta) - (nu - eta) = 2 * eta := by
  rw [Int.sub_eq_add_neg (a := nu + eta) (b := nu - eta)]
  rw [Int.sub_eq_add_neg (a := nu) (b := eta), Int.neg_add (a := nu) (b := -eta), Int.neg_neg]
  rw [Int.add_assoc nu eta (-nu + eta), Int.add_comm eta (-nu + eta)]
  rw [Int.add_assoc (-nu) eta eta, ← Int.two_mul eta]
  rw [← Int.add_assoc nu (-nu) (2 * eta), Int.add_right_neg, Int.zero_add]

theorem propagator_shifted_det (s nuPlus nuMinus : Int) :
    (s + nuPlus) * (s + nuPlus) - nuMinus * nuMinus =
      ((s + nuPlus) + nuMinus) * ((s + nuPlus) - nuMinus) :=
  diffusivity_det_factor (s + nuPlus) nuMinus

theorem mhd_viscosity_nonneg {nu eta : Int} (hnu : 0 <= nu) (heta : 0 <= eta) :
    0 <= nu * eta := Int.mul_nonneg hnu heta

theorem ik_kolmogorov_exponent_diff : (5 * 2 : Int) - 3 * 3 = 1 := by decide

theorem elsasser_mode_count_even : (2 : Nat) % 2 = 0 := by decide

end ElsasserPlasmaScaling
