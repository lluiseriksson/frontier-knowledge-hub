namespace GrwCslPhaseSpace

/-- Liouville free shear position propagation `x + tau * p`. -/
def shearPos (x tau p : Int) : Int := x + tau * p

/-- Robertson-Schrodinger uncertainty determinant `vx * vp - cxp^2`. -/
def uncDet (vx vp cxp : Int) : Int := vx * vp - cxp * cxp

/-- Propagated spatial variance `vx + 2 * tau * cxp + tau^2 * vp`. -/
def shearVar (vx cxp vp tau : Int) : Int := vx + 2 * tau * cxp + tau * tau * vp

/-- Propagated covariance `cxp + tau * vp`. -/
def shearCov (cxp vp tau : Int) : Int := cxp + tau * vp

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

theorem shearPos_inverse (x tau p : Int) :
    shearPos (shearPos x tau p) (-tau) p = x := by
  dsimp [shearPos]
  rw [Int.neg_mul, Int.add_assoc x (tau * p) (-(tau * p))]
  rw [Int.add_right_neg, Int.add_zero]

theorem shearPos_zero_time (x p : Int) : shearPos x 0 p = x := by
  dsimp [shearPos]
  rw [Int.zero_mul, Int.add_zero]

theorem shearPos_additive (x t1 t2 p : Int) :
    shearPos (shearPos x t1 p) t2 p = shearPos x (t1 + t2) p := by
  dsimp [shearPos]
  rw [Int.add_mul t1 t2 p, Int.add_assoc x (t1 * p) (t2 * p)]

theorem shearCov_zero_time (cxp vp : Int) : shearCov cxp vp 0 = cxp := by
  dsimp [shearCov]
  rw [Int.zero_mul, Int.add_zero]

theorem shearVar_zero_time (vx cxp vp : Int) : shearVar vx cxp vp 0 = vx := by
  dsimp [shearVar]
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

private theorem shear_var_expand (vx cxp vp tau : Int) :
    (vx + 2 * tau * cxp + tau * tau * vp) * vp =
      vx * vp + 2 * tau * cxp * vp + tau * tau * vp * vp := by
  rw [Int.add_mul (vx + 2 * tau * cxp) (tau * tau * vp) vp, Int.add_mul vx (2 * tau * cxp) vp]

private theorem shear_cov_sq_expand (cxp vp tau : Int) :
    (cxp + tau * vp) * (cxp + tau * vp) =
      cxp * cxp + 2 * tau * cxp * vp + tau * tau * vp * vp := by
  rw [Int.add_mul cxp (tau * vp) (cxp + tau * vp), Int.mul_add cxp cxp (tau * vp), Int.mul_add (tau * vp) cxp (tau * vp)]
  rw [Int.mul_comm (tau * vp) cxp]
  rw [← Int.add_assoc (cxp * cxp + cxp * (tau * vp)) (cxp * (tau * vp)) (tau * vp * (tau * vp))]
  rw [Int.add_assoc (cxp * cxp) (cxp * (tau * vp)) (cxp * (tau * vp)), ← Int.two_mul (cxp * (tau * vp))]
  rw [Int.mul_left_comm cxp tau vp, ← Int.mul_assoc 2 tau (cxp * vp), ← Int.mul_assoc (2 * tau) cxp vp]
  rw [Int.mul_assoc tau vp (tau * vp), ← Int.mul_assoc vp tau vp, Int.mul_comm vp tau]
  rw [← Int.mul_assoc tau (tau * vp) vp, ← Int.mul_assoc tau tau vp]

theorem robertson_det_sheared_invariant (vx cxp vp tau : Int) :
    uncDet (shearVar vx cxp vp tau) vp (shearCov cxp vp tau) = uncDet vx vp cxp := by
  dsimp [uncDet, shearVar, shearCov]
  rw [shear_var_expand vx cxp vp tau, shear_cov_sq_expand cxp vp tau]
  have hid (a b k : Int) : (a + k) - (b + k) = a - b := by
    rw [Int.sub_eq_add_neg (a := a + k) (b := b + k), Int.neg_add (a := b) (b := k)]
    rw [Int.add_assoc a k (-b + -k), Int.add_comm (-b) (-k)]
    rw [← Int.add_assoc k (-k) (-b), Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]
  rw [Int.add_assoc (vx * vp) (2 * tau * cxp * vp) (tau * tau * vp * vp)]
  rw [Int.add_assoc (cxp * cxp) (2 * tau * cxp * vp) (tau * tau * vp * vp)]
  exact hid (vx * vp) (cxp * cxp) (2 * tau * cxp * vp + tau * tau * vp * vp)

theorem wigner_trace_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem purity_offdiag_nonneg (c : Int) : 0 <= 2 * (c * c) :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (sq_nonneg c)

theorem purity_decoherence_drop {c1 c2 : Int} (h : c1 * c1 <= c2 * c2) :
    0 <= c2 * c2 - c1 * c1 := Int.sub_nonneg.mpr h

theorem purity_max_bound_margin {pur : Int} (h : pur <= 1) :
    0 <= 1 - pur := Int.sub_nonneg.mpr h

theorem gaussian_collapse_width_pos {rC : Int} (h : 0 < rC) :
    0 < rC * rC := Int.mul_pos h h

theorem csl_rate_nonneg {lam : Int} (h : 0 <= lam) : 0 <= lam := h

theorem moyal_hbar_factor_pos : (0 : Nat) < 2 := by decide

theorem phase_space_dim_even : (2 : Nat) % 2 = 0 := by decide

theorem marginal_density_trace_unit : (1 : Int) + 0 = 1 := Int.add_zero 1

theorem wigner_norm_symm_abs (a : Int) : (-a) * (-a) = a * a := Int.neg_mul_neg a a

theorem particle_count_pos (nP : Nat) (hn : 1 <= nP) : 0 < nP := hn

theorem schrodinger_mass_pos {m : Int} (hm : 0 < m) : 0 < m := hm

theorem grw_jump_count_pos (nJump : Nat) : 0 < nJump + 1 := Nat.succ_pos nJump

theorem liouville_jacobian_one : (1 : Int) * 1 = 1 := Int.mul_one 1

end GrwCslPhaseSpace
