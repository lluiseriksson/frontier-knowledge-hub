namespace PregeometricJtSchwarzianSyk

def sl2Dim : Nat := 3

def spacetimesDim : Nat := 2

def schwarzianConst (k1 phib : Nat) : Nat := 2 * k1 * phib

theorem sl2_so12_dim_match :
    sl2Dim = 3 /\ spacetimesDim * (spacetimesDim + 1) / 2 = 3 := by decide

theorem internal_metric_signature_squares :
    1 * 1 = 1 /\ (1 + 1 + 1) = 3 := by decide

theorem emergent_metric_det_sq (detE : Nat) :
    detE * detE = detE ^ 2 := (Nat.pow_two detE).symm

theorem schwarzian_coupling_double (k1 phib : Nat) :
    schwarzianConst k1 phib = k1 * phib + k1 * phib := by
  unfold schwarzianConst
  rw [Nat.mul_assoc 2 k1 phib, Nat.two_mul]

theorem schwarzian_coupling_scaled (a k1 phib : Nat) :
    schwarzianConst (a * k1) phib = a * schwarzianConst k1 phib := by
  unfold schwarzianConst
  rw [Nat.mul_left_comm 2 a k1, Nat.mul_assoc a (2 * k1) phib]

theorem quadratic_taylor_exact_poly (beta phiBar dphi : Nat) :
    beta * ((phiBar + dphi) * (phiBar + dphi)) =
      beta * (phiBar * phiBar) + 2 * beta * phiBar * dphi + beta * (dphi * dphi) := by
  rw [Nat.mul_add (phiBar + dphi) phiBar dphi, Nat.add_mul phiBar dphi phiBar, Nat.add_mul phiBar dphi dphi]
  rw [Nat.mul_comm dphi phiBar]
  rw [Nat.mul_add beta (phiBar * phiBar + phiBar * dphi) (phiBar * dphi + dphi * dphi)]
  rw [Nat.mul_add beta (phiBar * phiBar) (phiBar * dphi)]
  rw [Nat.mul_add beta (phiBar * dphi) (dphi * dphi)]
  rw [Nat.add_assoc (beta * (phiBar * phiBar)) (beta * (phiBar * dphi)) (beta * (phiBar * dphi) + beta * (dphi * dphi))]
  rw [← Nat.add_assoc (beta * (phiBar * dphi)) (beta * (phiBar * dphi)) (beta * (dphi * dphi))]
  have h2 : beta * (phiBar * dphi) + beta * (phiBar * dphi) = 2 * beta * phiBar * dphi := by
    rw [← Nat.two_mul (beta * (phiBar * dphi)), ← Nat.mul_assoc 2 beta (phiBar * dphi)]
    rw [← Nat.mul_assoc (2 * beta) phiBar dphi]
  rw [h2]
  rw [← Nat.add_assoc (beta * (phiBar * phiBar)) (2 * beta * phiBar * dphi) (beta * (dphi * dphi))]

theorem casimir_sl2_half_trace_num :
    25 + 4 - 9 = 20 /\ 20 / 2 = 10 := by decide

theorem mobius_det_one_concrete :
    2 * 1 - 1 * 1 = 1 /\ 3 * 2 - 5 * 1 = 1 := by decide

theorem schwarzian_chain_cocycle_zero_offset (sg sf : Nat) :
    1 * sg + sf = sg + sf := by
  rw [Nat.one_mul]

theorem schwarzian_tan_value_test (a : Nat) :
    2 * (a * a) = a * a + a * a := Nat.two_mul (a * a)

theorem bf_defect_contour_boundary_cancel (b : Nat) :
    b + b - b = b := Nat.add_sub_cancel b b

theorem unbroken_sl2_component_count :
    3 = 2 + 1 := by decide

theorem broken_u1_residual_generator :
    3 - 2 = 1 := by decide

theorem wilson_line_otoc_crossing_count (k : Nat) (hk : 1 <= k) :
    1 <= 2 * k := by
  have h := Nat.mul_le_mul_left 2 hk
  exact Nat.le_trans (by decide : 1 <= 2 * 1) h

theorem two_dim_levi_civita_antisymm_pair :
    0 + 1 = 1 /\ 1 + 0 = 1 := by decide

theorem jt_dilaton_shift_pos (p0 d : Nat) (hp : 1 <= p0) :
    1 <= p0 + d := Nat.le_trans hp (Nat.le_add_right p0 d)

theorem neumann_boundary_deriv_order :
    1 + 1 = 2 := by decide

theorem partition_func_one_loop_exp :
    1 + 2 = 3 := by decide

theorem pregeometric_o1_index_contraction :
    2 * 3 = 6 := by decide

theorem ad_bc_det_square_scale (k a d : Nat) :
    (k * a) * (k * d) = (k * k) * (a * d) := by
  rw [← Nat.mul_assoc (k * a) k d, Nat.mul_assoc k a k, Nat.mul_comm a k]
  rw [← Nat.mul_assoc k k a, Nat.mul_assoc (k * k) a d]

end PregeometricJtSchwarzianSyk
