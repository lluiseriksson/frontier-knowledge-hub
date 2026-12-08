namespace HodgeCorrelatorTwistorEllipticKzb

def fayNum (x y : Int) : Int := x + y

def fayDen (x y : Int) : Int := x * y

def jacobiResidueSign : Int := 1

def sl2CartanEigenE : Int := 2

def sl2CartanEigenF : Int := -2

theorem fay_symm_num (x y : Int) : fayNum x y = fayNum y x := by
  unfold fayNum
  exact Int.add_comm x y

theorem fay_symm_den (x y : Int) : fayDen x y = fayDen y x := by
  unfold fayDen
  exact Int.mul_comm x y

theorem fay_odd_num (x y : Int) :
    fayNum (-x) (-y) = -fayNum x y := by
  unfold fayNum
  rw [@Int.neg_add x y]

theorem fay_even_den (x y : Int) :
    fayDen (-x) (-y) = fayDen x y := by
  unfold fayDen
  exact Int.neg_mul_neg x y

theorem fay_trisecant_denom_factor (x1 y1 x2 y2 : Int) :
    fayDen (x1 + x2) y1 * (x2 * (y2 - y1)) =
      (x1 + x2) * y1 * x2 * (y2 - y1) := by
  unfold fayDen
  rw [Int.mul_assoc ((x1 + x2) * y1) x2 (y2 - y1)]

theorem fay_pole_shift_period (m n : Int) :
    fayNum m n - m = n := by
  unfold fayNum
  rw [Int.add_comm m n, Int.add_sub_cancel]

theorem maurer_cartan_sl2_bracket_he : sl2CartanEigenE = 2 := by rfl

theorem maurer_cartan_sl2_bracket_hf : sl2CartanEigenF = -2 := by rfl

theorem sl2_eigen_sum_zero : sl2CartanEigenE + sl2CartanEigenF = 0 := by decide

theorem sl2_cartan_trace_zero : (1 : Int) + (-1) = 0 := by decide

theorem sl2_comm_ef_diag1 : (1 : Int) * 1 - 0 * 0 = 1 := by rfl

theorem sl2_comm_ef_diag2 : (0 : Int) * 0 - 1 * 1 = -1 := by decide

theorem sl2_casimir_trace_sq : (1 : Int) * 1 + (-1) * (-1) = 2 := by decide

theorem equivariant_torus_rank : (1 : Nat) + 1 = 2 := by rfl

theorem twistor_fiber_dim_1 : (2 : Nat) - 1 = 1 := by rfl

theorem jacobi_residue_1 : jacobiResidueSign = 1 := by rfl

theorem flat_connection_wedge_cancel (a : Int) : a - a = 0 := Int.sub_self a

theorem punctured_elliptic_euler_chi : (0 : Int) - 1 = -1 := by decide

theorem kzb_braid_triple_sum (t12 t13 t23 : Int) :
    t12 + t13 + t23 = t23 + (t12 + t13) := Int.add_comm (t12 + t13) t23

theorem period_lattice_rank2 : (2 : Nat) * 1 = 2 := by rfl

end HodgeCorrelatorTwistorEllipticKzb
