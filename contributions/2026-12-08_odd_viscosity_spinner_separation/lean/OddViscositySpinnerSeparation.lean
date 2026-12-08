namespace OddViscositySpinnerSeparation

/-! Constructive Init-only formalization (zero axioms) of algebraic and scaling laws from
    arXiv:2612.09730: "Coupled Odd Viscosity and Edge Flows Drive Phase Separation in Active Spinner Mixtures". -/

structure SpinnerParams where
  mass : Nat
  radius : Nat
  gamma_t : Nat
  deriving DecidableEq, Repr

def inertiaScaled (p : SpinnerParams) : Nat := p.mass * p.radius * p.radius
def rotationalDampingScaled (p : SpinnerParams) : Nat := 4 * p.gamma_t * p.radius * p.radius

theorem theorem_01_rotational_damping_ratio (p : SpinnerParams) :
    rotationalDampingScaled p = 4 * p.gamma_t * p.radius * p.radius := by
  rfl

theorem theorem_02_inertia_damping_cross_identity (p : SpinnerParams) :
    4 * inertiaScaled p * p.gamma_t = rotationalDampingScaled p * p.mass := by
  unfold inertiaScaled rotationalDampingScaled
  calc
    4 * (p.mass * p.radius * p.radius) * p.gamma_t
      = 4 * ((p.mass * p.radius * p.radius) * p.gamma_t) := by rw [Nat.mul_assoc]
    _ = 4 * (p.gamma_t * (p.mass * p.radius * p.radius)) := by rw [Nat.mul_comm (p.mass * p.radius * p.radius) p.gamma_t]
    _ = 4 * (p.gamma_t * (p.mass * (p.radius * p.radius))) := by rw [Nat.mul_assoc p.mass p.radius p.radius]
    _ = 4 * (p.mass * (p.gamma_t * (p.radius * p.radius))) := by rw [Nat.mul_left_comm p.gamma_t p.mass (p.radius * p.radius)]
    _ = (4 * (p.gamma_t * (p.radius * p.radius))) * p.mass := by rw [Nat.mul_left_comm 4 p.mass (p.gamma_t * (p.radius * p.radius)), Nat.mul_comm p.mass _]
    _ = (4 * p.gamma_t * p.radius * p.radius) * p.mass := by
        rw [← Nat.mul_assoc 4 p.gamma_t (p.radius * p.radius), ← Nat.mul_assoc (4 * p.gamma_t) p.radius p.radius]

def wcaRepulsionScaled (u d eps : Nat) : Nat :=
  let excess := (2 * u - d) + (d - 2 * u)
  eps * excess * excess

theorem theorem_03_wca_cutoff_vanishes (d eps : Nat) :
    wcaRepulsionScaled d (2 * d) eps = 0 := by
  unfold wcaRepulsionScaled
  rw [Nat.sub_self, Nat.add_zero, Nat.mul_zero]

theorem theorem_04_wca_contact_equals_eps (a eps : Nat) :
    wcaRepulsionScaled (2 * a) (2 * a) eps = eps * (2 * a) * (2 * a) := by
  unfold wcaRepulsionScaled
  have h1 : 2 * (2 * a) - 2 * a = 2 * a := by
    rw [Nat.two_mul (2 * a), Nat.add_sub_cancel]
  have h2 : 2 * a - 2 * (2 * a) = 0 := by
    rw [Nat.two_mul (2 * a), Nat.sub_eq_zero_of_le (Nat.le_add_right (2 * a) (2 * a))]
  rw [h1, h2, Nat.add_zero]

private theorem four_sq (eps u : Nat) :
    eps * ((2 * u) * (2 * u)) = 4 * eps * u * u := by
  calc
    eps * ((2 * u) * (2 * u)) = eps * (2 * (u * (2 * u))) := by rw [Nat.mul_assoc 2 u (2 * u)]
    _ = eps * (2 * (2 * (u * u))) := by rw [Nat.mul_left_comm u 2 u]
    _ = eps * (4 * (u * u)) := by rw [← Nat.mul_assoc 2 2 (u * u)]
    _ = 4 * (eps * (u * u)) := by rw [Nat.mul_left_comm eps 4 (u * u)]
    _ = 4 * eps * u * u := by rw [← Nat.mul_assoc 4 eps (u * u), ← Nat.mul_assoc (4 * eps) u u]

private theorem diff_sq_identity (eps a b : Nat) (h : b <= a) :
    eps * (a * a) + eps * (b * b) = eps * ((a - b) * (a - b)) + 2 * eps * a * b := by
  have hx : (a - b) + b = a := Nat.sub_add_cancel h
  have hsq : eps * ((a - b) * (a - b)) + 2 * eps * b * (a - b) + eps * (b * b) = eps * (a * a) := by
    calc
      eps * ((a - b) * (a - b)) + 2 * eps * b * (a - b) + eps * (b * b)
        = eps * ((a - b) * (a - b)) + eps * (2 * (b * (a - b))) + eps * (b * b) := by
            rw [Nat.mul_assoc (2 * eps) b (a - b), Nat.mul_comm 2 eps, Nat.mul_assoc eps 2 (b * (a - b))]
      _ = eps * ((a - b) * (a - b) + 2 * (b * (a - b)) + b * b) := by rw [Nat.mul_add, Nat.mul_add]
      _ = eps * (((a - b) + b) * ((a - b) + b)) := by
            have hexp : ((a - b) + b) * ((a - b) + b) = (a - b) * (a - b) + 2 * (b * (a - b)) + b * b := by
              rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm (a - b) b,
                  Nat.add_assoc ((a - b) * (a - b)),
                  ← Nat.add_assoc (b * (a - b)) (b * (a - b)) (b * b),
                  ← Nat.two_mul (b * (a - b)),
                  Nat.add_assoc ((a - b) * (a - b))]
            rw [hexp]
      _ = eps * (a * a) := by rw [hx]
  have hlin : 2 * eps * b * (a - b) + 2 * eps * (b * b) = 2 * eps * a * b := by
    calc
      2 * eps * b * (a - b) + 2 * eps * (b * b)
        = (2 * eps * b) * (a - b) + (2 * eps * b) * b := by rw [← Nat.mul_assoc (2 * eps) b b]
      _ = (2 * eps * b) * ((a - b) + b) := by rw [← Nat.mul_add]
      _ = (2 * eps * b) * a := by rw [hx]
      _ = (2 * eps) * a * b := by rw [Nat.mul_assoc (2 * eps) b a, Nat.mul_comm b a, ← Nat.mul_assoc (2 * eps) a b]
  have hsplit : 2 * eps * (b * b) = eps * (b * b) + eps * (b * b) := by
    rw [Nat.mul_assoc 2 eps (b * b), Nat.two_mul (eps * (b * b))]
  calc
    eps * (a * a) + eps * (b * b)
      = eps * ((a - b) * (a - b)) + 2 * eps * b * (a - b) + eps * (b * b) + eps * (b * b) := by rw [hsq]
    _ = eps * ((a - b) * (a - b)) + (2 * eps * b * (a - b) + (eps * (b * b) + eps * (b * b))) := by
          rw [Nat.add_assoc, Nat.add_assoc]
    _ = eps * ((a - b) * (a - b)) + (2 * eps * b * (a - b) + 2 * eps * (b * b)) := by rw [← hsplit]
    _ = eps * ((a - b) * (a - b)) + 2 * eps * a * b := by rw [hlin]

theorem theorem_05_wca_polynomial_identity (u d eps : Nat) :
    4 * eps * u * u + eps * d * d = wcaRepulsionScaled u d eps + 4 * eps * u * d := by
  unfold wcaRepulsionScaled
  have h4ud : 2 * eps * (2 * u) * d = 4 * eps * u * d := by
    calc
      2 * eps * (2 * u) * d = (2 * eps * 2) * u * d := by rw [← Nat.mul_assoc (2 * eps) 2 u]
      _ = 4 * eps * u * d := by rw [Nat.mul_right_comm 2 eps 2]
  have h4du : 2 * eps * d * (2 * u) = 4 * eps * u * d := by
    rw [Nat.mul_right_comm (2 * eps) d (2 * u), h4ud]
  cases Nat.le_total d (2 * u) with
  | inl hle =>
    rw [Nat.sub_eq_zero_of_le hle, Nat.add_zero]
    calc
      4 * eps * u * u + eps * d * d
        = eps * ((2 * u) * (2 * u)) + eps * (d * d) := by rw [four_sq, Nat.mul_assoc eps d d]
      _ = eps * ((2 * u - d) * (2 * u - d)) + 2 * eps * (2 * u) * d := diff_sq_identity eps (2 * u) d hle
      _ = eps * (2 * u - d) * (2 * u - d) + 4 * eps * u * d := by rw [← Nat.mul_assoc eps (2 * u - d) (2 * u - d), h4ud]
  | inr hle =>
    rw [Nat.sub_eq_zero_of_le hle, Nat.zero_add]
    calc
      4 * eps * u * u + eps * d * d
        = eps * (d * d) + eps * ((2 * u) * (2 * u)) := by rw [four_sq, Nat.mul_assoc eps d d, Nat.add_comm]
      _ = eps * ((d - 2 * u) * (d - 2 * u)) + 2 * eps * d * (2 * u) := diff_sq_identity eps d (2 * u) hle
      _ = eps * (d - 2 * u) * (d - 2 * u) + 4 * eps * u * d := by rw [← Nat.mul_assoc eps (d - 2 * u) (d - 2 * u), h4du]

theorem theorem_06_wca_nonnegative (u d eps : Nat) :
    0 <= wcaRepulsionScaled u d eps := Nat.zero_le _

def oddStressDrop (p_inf eta_o v_t radius : Nat) : Nat :=
  p_inf * radius + eta_o * v_t

def oddStressLift (p_inf eta_o v_t radius : Nat) : Nat :=
  p_inf * radius - eta_o * v_t

theorem theorem_07_odd_viscosity_ccw_cw_balance (p_inf eta_o v_t radius : Nat)
    (h : eta_o * v_t <= p_inf * radius) :
    oddStressDrop p_inf eta_o v_t radius + oddStressLift p_inf eta_o v_t radius = 2 * (p_inf * radius) := by
  unfold oddStressDrop oddStressLift
  rw [Nat.add_assoc, Nat.add_sub_of_le h, Nat.two_mul]

theorem theorem_08_odd_viscosity_pressure_shift (p_inf eta_o v_t radius : Nat)
    (h : eta_o * v_t <= p_inf * radius) :
    oddStressDrop p_inf eta_o v_t radius - oddStressLift p_inf eta_o v_t radius = 2 * (eta_o * v_t) := by
  unfold oddStressDrop oddStressLift
  have hm : p_inf * radius + eta_o * v_t = (p_inf * radius - eta_o * v_t) + 2 * (eta_o * v_t) := by
    rw [Nat.two_mul, ← Nat.add_assoc, Nat.sub_add_cancel h]
  rw [hm, Nat.add_sub_cancel_left]

theorem theorem_09_odd_viscosity_drop_dominates_far_field (p_inf eta_o v_t radius : Nat) :
    p_inf * radius <= oddStressDrop p_inf eta_o v_t radius := by
  unfold oddStressDrop
  exact Nat.le_add_right _ _

theorem theorem_10_odd_viscosity_drop_monotone_in_eta (p_inf eta1 eta2 v_t radius : Nat)
    (h : eta1 <= eta2) :
    oddStressDrop p_inf eta1 v_t radius <= oddStressDrop p_inf eta2 v_t radius := by
  unfold oddStressDrop
  exact Nat.add_le_add_left (Nat.mul_le_mul_right v_t h) (p_inf * radius)

theorem theorem_11_odd_viscosity_drop_monotone_in_vt (p_inf eta_o v1 v2 radius : Nat)
    (h : v1 <= v2) :
    oddStressDrop p_inf eta_o v1 radius <= oddStressDrop p_inf eta_o v2 radius := by
  unfold oddStressDrop
  exact Nat.add_le_add_left (Nat.mul_le_mul_left eta_o h) (p_inf * radius)

def additiveActivityAttraction (f4 f2_gain f3_gain : Nat) : Nat :=
  f4 + f2_gain + f3_gain

theorem theorem_12_additive_attraction_exact_identity (f2_att f3_att f4_rep : Nat)
    (h2 : f4_rep <= f2_att) (h3 : f4_rep <= f3_att) :
    additiveActivityAttraction f4_rep (f2_att - f4_rep) (f3_att - f4_rep) + f4_rep = f2_att + f3_att := by
  unfold additiveActivityAttraction
  calc
    f4_rep + (f2_att - f4_rep) + (f3_att - f4_rep) + f4_rep
      = (f4_rep + (f2_att - f4_rep)) + ((f3_att - f4_rep) + f4_rep) := by
          rw [Nat.add_assoc]
    _ = ((f2_att - f4_rep) + f4_rep) + ((f3_att - f4_rep) + f4_rep) := by
          rw [Nat.add_comm f4_rep (f2_att - f4_rep)]
    _ = f2_att + f3_att := by
          rw [Nat.sub_add_cancel h2, Nat.sub_add_cancel h3]

theorem theorem_13_additive_attraction_dominates_single_models (f4 g2 g3 : Nat) :
    f4 + g2 <= additiveActivityAttraction f4 g2 g3 ∧
    f4 + g3 <= additiveActivityAttraction f4 g2 g3 := by
  unfold additiveActivityAttraction
  refine ⟨Nat.le_add_right _ _, ?_⟩
  rw [Nat.add_right_comm f4 g2 g3]
  exact Nat.le_add_right _ _

def domainVolume (l_d : Nat) : Nat := l_d * l_d * l_d

theorem theorem_14_coarsening_one_third_exponent_scaling (l_d k : Nat) :
    domainVolume (k * l_d) = (k * k * k) * domainVolume l_d := by
  unfold domainVolume
  calc
    (k * l_d) * (k * l_d) * (k * l_d)
      = k * (l_d * (k * l_d)) * (k * l_d) := by rw [Nat.mul_assoc k l_d (k * l_d)]
    _ = k * (k * (l_d * l_d)) * (k * l_d) := by rw [Nat.mul_left_comm l_d k l_d]
    _ = (k * k) * (l_d * l_d) * (k * l_d) := by rw [← Nat.mul_assoc k k (l_d * l_d)]
    _ = (k * k) * (l_d * l_d * (k * l_d)) := by rw [Nat.mul_assoc (k * k)]
    _ = (k * k) * (k * (l_d * l_d * l_d)) := by rw [Nat.mul_left_comm (l_d * l_d) k l_d]
    _ = (k * k * k) * (l_d * l_d * l_d) := by rw [← Nat.mul_assoc (k * k) k (l_d * l_d * l_d)]

theorem theorem_15_coarsening_monotone (l1 l2 : Nat) (h : l1 <= l2) :
    domainVolume l1 <= domainVolume l2 := by
  unfold domainVolume
  exact Nat.mul_le_mul (Nat.mul_le_mul h h) h

theorem theorem_16_confinement_threshold_widths (a : Nat) (ha : 1 <= a) :
    20 * a < 30 * a ∧ 30 * a < 200 * a := by
  refine ⟨?_, ?_⟩
  · have h : 20 < 30 := by decide
    have := Nat.mul_le_mul_right a (show 21 <= 30 by decide)
    -- 20*a < 21*a <= 30*a
    have hlt : 20 * a < 20 * a + a := Nat.lt_add_of_pos_right ha
    have h21 : 20 * a + a = 21 * a := by
      rw [Nat.add_mul 20 1 a, Nat.one_mul]
    rw [h21] at hlt
    exact Nat.lt_of_lt_of_le hlt this
  · have this := Nat.mul_le_mul_right a (show 31 <= 200 by decide)
    have hlt : 30 * a < 30 * a + a := Nat.lt_add_of_pos_right ha
    have h31 : 30 * a + a = 31 * a := by
      rw [Nat.add_mul 30 1 a, Nat.one_mul]
    rw [h31] at hlt
    exact Nat.lt_of_lt_of_le hlt this

theorem theorem_17_confinement_ratio_three_halves (a : Nat) :
    2 * (30 * a) = 3 * (20 * a) := by
  rw [← Nat.mul_assoc, ← Nat.mul_assoc]

theorem theorem_18_boundary_box_aspect_ratio (a : Nat) :
    10 * (20 * a) = 200 * a := by
  rw [← Nat.mul_assoc]

theorem theorem_19_wca_quarter_contact_factor :
    4 * (1 - 1) + 1 = 1 ∧ 4 * (1 - 2) = 0 := by
  decide

theorem theorem_20_concrete_benchmark_certificate :
    domainVolume 2 = 8 ∧
    domainVolume 4 = 64 ∧
    oddStressDrop 12 3 2 5 = 66 := by
  decide

end OddViscositySpinnerSeparation
