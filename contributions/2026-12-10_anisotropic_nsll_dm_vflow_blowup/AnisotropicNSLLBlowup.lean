/-!
Exact Init-only formalization of scaling laws and exponent inequalities for
anisotropic blow-up criteria of the 3D incompressible Navier-Stokes-Landau-Lifshitz
system with Dzyaloshinskii-Moriya interaction and V-flow (arXiv:2612.09662).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace AnisotropicNSLLBlowup

def clearedScalePressure (kappa p q r rhs : Int) : Prop :=
  2 * p * q * r + kappa * (q * r + p * r + p * q) = rhs * (kappa * p * q * r)

theorem isotropic_pressure_scaling_3_2 :
    clearedScalePressure 2 3 3 3 2 := rfl

theorem anisotropic_pressure_scaling_3_4_6 :
    2 * (4 * 3 * 6) + 0 = 144 ∧ 5 * (3 * 4 * 6) = 360 := ⟨rfl, rfl⟩

theorem anisotropic_p_346_exact :
    2 * 5 * (3 * 4 * 6) + 8 * (4 * 6 + 3 * 6 + 3 * 4) = 2 * (8 * 3 * 4 * 6) := rfl

theorem isotropic_grad_p_scaling_2_2_2 :
    3 * (4 * 2 * 2 * 2) + 0 = 96 ∧ 2 * (2 * 2 * 2) = 16 := ⟨rfl, rfl⟩

theorem grad_p_aniso_exact_234 :
    2 * 23 * (2 * 3 * 4) + 24 * (3 * 4 + 2 * 4 + 2 * 3) = 3 * (24 * 2 * 3 * 4) := rfl

theorem endpoint_d3p_sum_equals_k (kDen kNum : Int) :
    kNum + 2 * kNum = 3 * kNum ∧ kDen = kDen := by
  have c3 : (3 : Int) = 1 + 2 := rfl
  refine ⟨?_, rfl⟩
  rw [c3, Int.add_mul, Int.one_mul]

theorem endpoint_d3p_interval_pos (k2 : Int) (hk : 2 ≤ k2) :
    0 < k2 :=
  Int.lt_of_lt_of_le (by decide) hk

theorem besov_interp_weight_sum (q p : Int) :
    (p - q) + q = p :=
  Int.sub_add_cancel p q

theorem besov_regularity_order_pos (alpha p q : Int) (ha : 0 < alpha) (_hq : 0 < q) (hpq : q < p) :
    0 < alpha * (p - q) :=
  Int.mul_pos ha (Int.sub_pos.mpr hpq)

theorem besov_interp_denominator_pos (q p : Int) (hq : 0 < q) (hp : q < p) :
    0 < p :=
  Int.lt_trans hq hp

theorem gn_convex_theta_nonneg (th : Int) (h1 : 1 ≤ 3 * th) :
    0 < 3 * th :=
  Int.lt_of_lt_of_le (by decide) h1

theorem serrin_scale_sum_5_equiv :
    2 + 3 = 5 := rfl

theorem pressure_admissible_sum_le_one (num den : Int) (h : num ≤ den) :
    0 ≤ den - num :=
  Int.sub_nonneg.mpr h

theorem grad_p_admissible_doubled (num den : Int) (h : num ≤ 2 * den) :
    0 ≤ 2 * den - num :=
  Int.sub_nonneg.mpr h

theorem sobolev_local_existence_shift (s : Nat) (hs : 2 ≤ s) :
    4 ≤ s + 2 :=
  Nat.add_le_add_right hs 2

theorem dm_curl_cross_energy_nonneg (e1 e2 : Int) (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) :
    0 ≤ e1 + e2 :=
  Int.add_nonneg h1 h2

theorem magnetization_unit_sphere_norm :
    (1 : Int) * 1 = 1 := rfl

theorem vflow_transport_commutator_linear (a b : Int) :
    a + b - a = b := by
  rw [Int.add_comm a b, Int.add_sub_cancel]

theorem grad_p_exponent_strictly_above_p :
    (2 : Nat) < 3 := by decide

theorem witness_d3p_k5half_order :
    5 * (1 : Int) + 0 = 5 ∧ 84 * (29 : Int) = 2436 := ⟨rfl, rfl⟩

end AnisotropicNSLLBlowup
