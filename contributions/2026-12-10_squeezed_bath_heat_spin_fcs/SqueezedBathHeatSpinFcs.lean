namespace SqueezedBathHeatSpinFcs

theorem kirchhoff_heat_spin_proportional (omega j1 j2 jm : Int)
    (hspin : j1 + j2 + jm = 0) :
    omega * j1 + omega * j2 + omega * jm = 0 := by
  rw [← Int.mul_add, ← Int.mul_add, hspin, Int.mul_zero]

theorem bogoliubov_hyperbolic_identity (u : Int) :
    (1 + u * u) * (1 + u * u) - (2 * u) * (2 * u) = (1 - u * u) * (1 - u * u) := by
  have hl : (1 + u * u) * (1 + u * u) = 1 + 2 * (u * u) + (u * u) * (u * u) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.one_mul, Int.mul_one]
    have h2 : u * u + u * u = 2 * (u * u) := (Int.two_mul (u * u)).symm
    have ha : (1 + u * u) + (u * u + (u * u) * (u * u)) = 1 + (u * u + u * u) + (u * u) * (u * u) := by ac_rfl
    rw [ha, h2]
  have hr : (1 - u * u) * (1 - u * u) = 1 - 2 * (u * u) + (u * u) * (u * u) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.one_mul, Int.mul_one]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have h2 : -(u * u) + -(u * u) = -(2 * (u * u)) := by
      rw [← Int.neg_add, ← Int.two_mul]
    have har : (1 + -(u * u)) + (-(u * u) + (u * u) * (u * u)) = 1 + (-(u * u) + -(u * u)) + (u * u) * (u * u) := by ac_rfl
    rw [har, h2]
  rw [hl, hr]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h24 : (2 * (u * u)) + -((2 * u) * (2 * u)) = -(2 * (u * u)) := by
    have p : (2 * u) * (2 * u) = 2 * (2 * (u * u)) := by ac_rfl
    rw [p, Int.two_mul (2 * (u * u)), Int.neg_add]
    have ha : 2 * (u * u) + (-(2 * (u * u)) + -(2 * (u * u))) = (2 * (u * u) + -(2 * (u * u))) + -(2 * (u * u)) :=
      (Int.add_assoc _ _ _).symm
    have z : 2 * (u * u) + -(2 * (u * u)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [ha, z, Int.zero_add]
  have har :
      (1 + 2 * (u * u) + (u * u) * (u * u)) + -((2 * u) * (2 * u)) =
      1 + ((2 * (u * u)) + -((2 * u) * (2 * u))) + (u * u) * (u * u) := by ac_rfl
  rw [har, h24]

theorem heisenberg_squeezed_variance_gap (n m : Int) (h : m * m <= n * (n + 1)) :
    0 <= n * (n + 1) - m * m :=
  Int.sub_nonneg_of_le h

theorem dark_pair_below_half (ipair iind : Int) (h : 2 * ipair < iind) :
    0 < iind - 2 * ipair :=
  Int.sub_pos_of_lt h

theorem spin_current_antisymmetric (jlk jkl : Int) (h : jlk + jkl = 0) :
    jlk = -jkl := by
  have h1 := congrArg (fun x => x + (-jkl)) h
  have har : (jlk + jkl) + (-jkl) = jlk + (jkl + -jkl) := Int.add_assoc jlk jkl (-jkl)
  have z : jkl + -jkl = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, z, Int.add_zero, Int.zero_add] at h1
  exact h1

theorem squeezed_photocurrent_zero_heat_pos (r : Int) (hr : 0 < r) :
    0 < r * r :=
  Int.mul_pos hr hr

theorem steady_state_derivative_zero (e : Int) :
    e - e = 0 :=
  Int.sub_self e

theorem cumulant_order_inc (j : Nat) :
    j < j + 1 :=
  Nat.lt_succ_self j

theorem counting_jump_partition (p0 pk : Int) (h : p0 + pk = 1) :
    1 - p0 = pk := by
  rw [← h, Int.add_comm p0 pk, Int.add_sub_cancel]

theorem heat_spin_half_factor : (1 : Nat) + 1 = 2 := rfl

theorem two_qubit_coupling_symm (j12 j21 : Int) (h : j12 = j21) :
    j12 - j21 = 0 := by
  rw [h, Int.sub_self]

theorem interqubit_current_dark_cancel (ji : Int) :
    ji + (-ji) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem node_energy_conservation (h1 h2 htot : Int) (h : h1 + h2 = htot) :
    htot - h2 = h1 := by
  rw [← h, Int.add_sub_cancel]

theorem amplification_gain_pos (g1 g2 : Int) (h1 : 0 < g1) (h2 : 0 < g2) :
    0 < g1 * g2 :=
  Int.mul_pos h1 h2

theorem bath_memory_kernel_nonneg (dt : Nat) :
    0 <= dt :=
  Nat.zero_le dt

theorem conditional_bloch_bound (x y z : Int) (hx : 0 <= x * x) (hy : 0 <= y * y) (hz : 0 <= z * z) :
    0 <= x * x + y * y + z * z :=
  Int.add_nonneg (Int.add_nonneg hx hy) hz

theorem homodyne_quadrature_comm (x p : Int) :
    x + p = p + x :=
  Int.add_comm x p

theorem fcs_count_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

theorem qubit_freq_pos (w : Int) (hw : 0 < w) :
    0 < w + 1 :=
  Int.lt_trans hw (Int.lt_succ w)

theorem reservoir_channels_assoc (c1 c2 c3 : Nat) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

end SqueezedBathHeatSpinFcs
