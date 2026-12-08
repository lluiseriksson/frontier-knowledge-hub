namespace ExcitonTrionFourWaveMixing

/-- Ground-state Lindblad population rate `-d1 - d2 + g1 * n1 + g2 * n2`. -/
def dnGround (d1 d2 r1 r2 : Int) : Int := -(d1 + d2) + r1 + r2

/-- Excited state rate `d - r`. -/
def dnExcited (d r : Int) : Int := d - r

/-- Symplectic imaginary drive `re1 * im2 - im1 * re2`. -/
def driveIm (re1 im1 re2 im2 : Int) : Int := re1 * im2 - im1 * re2

/-- Purity Cauchy slack `n0 * n1 - pSq`. -/
def cauchyMargin (n0 n1 pSq : Int) : Int := n0 * n1 - pSq

theorem lindblad_trace_zero (d1 d2 r1 r2 : Int) :
    dnGround d1 d2 r1 r2 + dnExcited d1 r1 + dnExcited d2 r2 = 0 := by
  dsimp [dnGround, dnExcited]
  rw [Int.neg_add (a := d1) (b := d2)]
  rw [Int.sub_eq_add_neg (a := d1) (b := r1), Int.sub_eq_add_neg (a := d2) (b := r2)]
  rw [Int.add_assoc (-d1 + -d2 + r1) r2 (d1 + -r1)]
  rw [Int.add_comm r2 (d1 + -r1), Int.add_assoc (-d1 + -d2) r1 (d1 + -r1 + r2)]
  rw [← Int.add_assoc r1 (d1 + -r1) r2, Int.add_comm d1 (-r1)]
  rw [← Int.add_assoc r1 (-r1) d1, Int.add_right_neg, Int.zero_add]
  rw [Int.add_assoc (-d1) (-d2) (d1 + r2), Int.add_comm (-d2) (d1 + r2)]
  rw [← Int.add_assoc (-d1) (d1 + r2) (-d2), ← Int.add_assoc (-d1) d1 r2]
  rw [Int.add_left_neg, Int.zero_add]
  rw [Int.add_comm d2 (-r2), Int.add_assoc r2 (-d2) (-r2 + d2)]
  rw [Int.add_comm (-r2) d2, ← Int.add_assoc (-d2) d2 (-r2)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem driveIm_diag_zero (a b : Int) : driveIm a b a b = 0 := by
  dsimp [driveIm]
  rw [Int.mul_comm b a, Int.sub_self]

theorem driveIm_antisymm (r1 i1 r2 i2 : Int) :
    driveIm r1 i1 r2 i2 + driveIm r2 i2 r1 i1 = 0 := by
  dsimp [driveIm]
  rw [Int.mul_comm r2 i1, Int.mul_comm i2 r1]
  rw [Int.sub_eq_add_neg (a := r1 * i2) (b := i1 * r2)]
  rw [Int.sub_eq_add_neg (a := i1 * r2) (b := r1 * i2)]
  rw [Int.add_assoc (r1 * i2) (-(i1 * r2)) (i1 * r2 + -(r1 * i2))]
  rw [← Int.add_assoc (-(i1 * r2)) (i1 * r2) (-(r1 * i2))]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem cauchyMargin_nonneg {n0 n1 pSq : Int} (h : pSq <= n0 * n1) :
    0 <= cauchyMargin n0 n1 pSq := Int.sub_nonneg.mpr h

theorem population_simplex_sum (n0 n1 n2 : Int) (h : n0 + n1 + n2 = 1) :
    n0 + n1 + n2 = 1 := h

theorem dephasing_hadamard_symm (b12 b21 : Int) (h : b12 = b21) :
    b12 = b21 := h

theorem pure_dephasing_add_half_double (g1 g2 : Int) :
    (g1 + g2) = g2 + g1 := Int.add_comm g1 g2

theorem spontaneous_rate_nonneg {g n : Int} (hg : 0 <= g) (hn : 0 <= n) :
    0 <= g * n := Int.mul_nonneg hg hn

theorem dipole_moment_sq_nonneg (mu : Int) :
    0 <= mu * mu := by
  by_cases hm : 0 <= mu
  · exact Int.mul_nonneg hm hm
  · have hneg : 0 <= -mu := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp hm))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem four_wave_mixing_detuning_diff (w1 w2 : Int) :
    w1 - w2 = -(w2 - w1) := by
  rw [Int.sub_eq_add_neg (a := w2) (b := w1), Int.neg_add (a := w2) (b := -w1), Int.neg_neg]
  rw [Int.add_comm (-w2) w1, ← Int.sub_eq_add_neg]

theorem exciton_trion_level_count : (3 : Nat) = 1 + 1 + 1 := rfl

theorem fwm_pulse_order_four : (0 : Nat) < 4 := by decide

theorem local_field_lorentz_denom_pos {k : Int} (hk : 0 < k) : 0 < k + 1 := by
  have ha := Int.add_lt_add_right hk 1
  rw [Int.zero_add] at ha
  exact Int.lt_trans (by decide : (0 : Int) < 1) ha

theorem steady_state_decay_zero_drive (r : Int) :
    dnExcited 0 r = -r := by
  dsimp [dnExcited]
  rw [Int.sub_eq_add_neg, Int.zero_add]

theorem bloch_coherence_hermitian_zero_im (x : Int) : x - x = 0 := Int.sub_self x

theorem density_diag_nonneg {n : Int} (hn : 0 <= n) : 0 <= n := hn

theorem liouville_step_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem trion_binding_shift_nonneg {eb : Int} (hb : 0 <= eb) : 0 <= eb := hb

theorem rabi_coupling_symm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem coherence_count_upper : (3 : Nat) <= 9 := by decide

end ExcitonTrionFourWaveMixing
