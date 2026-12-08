namespace NelsonQuantumRefFramesOpenSystems

/-- Doubled current velocity `bPlus + bMinus`. -/
def currentVel2 (bPlus bMinus : Int) : Int := bPlus + bMinus

/-- Doubled osmotic velocity `bPlus - bMinus`. -/
def osmoticVel2 (bPlus bMinus : Int) : Int := bPlus - bMinus

/-- Relative coordinate separation `xSys - xRef`. -/
def relFrameCoord (xSys xRef : Int) : Int := xSys - xRef

theorem nelson_forward_reconstruct (bPlus bMinus : Int) :
    currentVel2 bPlus bMinus + osmoticVel2 bPlus bMinus = 2 * bPlus := by
  dsimp [currentVel2, osmoticVel2]
  rw [Int.sub_eq_add_neg (a := bPlus) (b := bMinus)]
  rw [← Int.add_assoc (bPlus + bMinus) bPlus (-bMinus), Int.add_comm (bPlus + bMinus) bPlus]
  rw [← Int.add_assoc bPlus bPlus bMinus, Int.add_assoc (bPlus + bPlus) bMinus (-bMinus)]
  rw [Int.add_right_neg, Int.add_zero]
  exact (Int.two_mul bPlus).symm

theorem nelson_backward_reconstruct (bPlus bMinus : Int) :
    currentVel2 bPlus bMinus - osmoticVel2 bPlus bMinus = 2 * bMinus := by
  dsimp [currentVel2, osmoticVel2]
  rw [Int.sub_eq_add_neg (a := bPlus + bMinus) (b := bPlus - bMinus)]
  rw [Int.sub_eq_add_neg (a := bPlus) (b := bMinus), Int.neg_add (a := bPlus) (b := -bMinus), Int.neg_neg]
  rw [Int.add_assoc bPlus bMinus (-bPlus + bMinus), Int.add_comm bMinus (-bPlus + bMinus)]
  rw [Int.add_assoc (-bPlus) bMinus bMinus, ← Int.two_mul bMinus]
  rw [← Int.add_assoc bPlus (-bPlus) (2 * bMinus), Int.add_right_neg, Int.zero_add]

theorem osmoticVel2_boost_invariant (bPlus bMinus boost : Int) :
    osmoticVel2 (bPlus + boost) (bMinus + boost) = osmoticVel2 bPlus bMinus := by
  dsimp [osmoticVel2]
  rw [Int.sub_eq_add_neg (a := bPlus + boost) (b := bMinus + boost), Int.neg_add (a := bMinus) (b := boost)]
  rw [Int.add_assoc bPlus boost (-bMinus + -boost), Int.add_comm (-bMinus) (-boost)]
  rw [← Int.add_assoc boost (-boost) (-bMinus), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := bPlus) (b := bMinus)]

theorem osmoticVel2_time_reversal_invariant (bPlus bMinus : Int) :
    osmoticVel2 (-bMinus) (-bPlus) = osmoticVel2 bPlus bMinus := by
  dsimp [osmoticVel2]
  rw [Int.sub_eq_add_neg (a := -bMinus) (b := -bPlus), Int.neg_neg]
  rw [Int.add_comm (-bMinus) bPlus, ← Int.sub_eq_add_neg (a := bPlus) (b := bMinus)]

theorem currentVel2_time_reversal_neg (bPlus bMinus : Int) :
    currentVel2 (-bMinus) (-bPlus) = -(currentVel2 bPlus bMinus) := by
  dsimp [currentVel2]
  rw [← Int.neg_add (a := bMinus) (b := bPlus), Int.add_comm bMinus bPlus]

theorem relFrameCoord_shift (xSys xRef shift : Int) :
    relFrameCoord (xSys + shift) (xRef + shift) = relFrameCoord xSys xRef := by
  dsimp [relFrameCoord]
  rw [Int.sub_eq_add_neg (a := xSys + shift) (b := xRef + shift), Int.neg_add (a := xRef) (b := shift)]
  rw [Int.add_assoc xSys shift (-xRef + -shift), Int.add_comm (-xRef) (-shift)]
  rw [← Int.add_assoc shift (-shift) (-xRef), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := xSys) (b := xRef)]

theorem relFrameCoord_antisymm (xSys xRef : Int) :
    relFrameCoord xSys xRef = -(relFrameCoord xRef xSys) := by
  dsimp [relFrameCoord]
  rw [Int.neg_sub]

theorem relFrameCoord_self_zero (x : Int) : relFrameCoord x x = 0 := by
  dsimp [relFrameCoord]
  exact Int.sub_self x

theorem reducedMass_prod_lt_sum_scale {mBig mSmall : Int} (hm : 0 < mBig) (hs : 0 < mSmall) :
    0 < mBig + mSmall := Int.add_pos hm hs

theorem diffusion_coeff_pos {hbar m2 : Int} (hh : 0 < hbar) (hm : 0 < m2) :
    0 < hbar * m2 := Int.mul_pos hh hm

theorem centered_midpoint_vel_identity (xp x xm : Int) :
    (xp - x) + (x - xm) = xp - xm := by
  rw [Int.sub_eq_add_neg (a := xp) (b := x), Int.sub_eq_add_neg (a := x) (b := xm)]
  rw [Int.add_assoc xp (-x) (x + -xm), ← Int.add_assoc (-x) x (-xm)]
  rw [Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg (a := xp) (b := xm)]

theorem stochastic_kinetic_energy_nonneg (v u : Int) : 0 <= v * v + u * u := by
  have sv : 0 <= v * v := by
    cases Int.le_total 0 v with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -v := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have su : 0 <= u * u := by
    cases Int.le_total 0 u with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -u := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg sv su

theorem frame_momentum_cancel (p : Int) : p + (-p) = 0 := Int.add_right_neg p

theorem noise_variance_scale_pos {dt : Int} (h : 0 < dt) : 0 < 2 * dt :=
  Int.mul_pos (by decide : (0 : Int) < 2) h

theorem decoherence_entropy_nonneg {s1 s2 : Int} (h : s1 <= s2) : 0 <= s2 - s1 :=
  Int.sub_nonneg.mpr h

theorem open_system_dof_sum (nSys nEnv : Nat) : nSys + nEnv = nEnv + nSys :=
  Nat.add_comm nSys nEnv

theorem nelson_drift_linear_scale (k bPlus bMinus : Int) :
    currentVel2 (k * bPlus) (k * bMinus) = k * currentVel2 bPlus bMinus := by
  dsimp [currentVel2]
  exact (Int.mul_add k bPlus bMinus).symm

theorem wave_phase_shift_cancel (th1 th2 : Int) (h : th1 = th2) : th1 - th2 = 0 := by
  rw [h, Int.sub_self]

theorem markov_step_advance (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem brownian_increment_assoc (a b c : Int) : a + b + c = a + (b + c) :=
  Int.add_assoc a b c

end NelsonQuantumRefFramesOpenSystems
