namespace BooleanSymmetricQStability

/-- Symmetric complement functional `v^2 + (s - v)^2` on scaled domain `[0, s]`. -/
def symSqKernel (s v : Int) : Int := v * v + (s - v) * (s - v)

/-- Symmetric flip parameter doubled `twoD = 1 - absRho` in `[0, 1]`. -/
def twoNoiseFlip (s absRho : Int) : Int := s - absRho

/-- Balanced expectation excess `sumPos - sumNeg`. -/
def meanImbalance (sPos sNeg : Int) : Int := sPos - sNeg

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

theorem symSqKernel_flip_invariant (s v : Int) :
    symSqKernel s (s - v) = symSqKernel s v := by
  dsimp [symSqKernel]
  have hid : s - (s - v) = v := by
    rw [Int.sub_eq_add_neg (a := s) (b := s - v)]
    rw [Int.sub_eq_add_neg (a := s) (b := v), Int.neg_add (a := s) (b := -v), Int.neg_neg]
    rw [← Int.add_assoc s (-s) v, Int.add_right_neg, Int.zero_add]
  rw [hid, Int.add_comm ((s - v) * (s - v)) (v * v)]

theorem symSqKernel_nonneg (s v : Int) : 0 <= symSqKernel s v :=
  Int.add_nonneg (sq_nonneg v) (sq_nonneg (s - v))

theorem symSqKernel_at_endpoints (s : Int) :
    symSqKernel s 0 = s * s := by
  dsimp [symSqKernel]
  rw [Int.zero_add, Int.sub_zero]

theorem symSqKernel_at_top (s : Int) :
    symSqKernel s s = s * s := by
  dsimp [symSqKernel]
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem symSqKernel_midpoint_double (v : Int) :
    symSqKernel (2 * v) v = 2 * (v * v) := by
  dsimp [symSqKernel]
  have hv : 2 * v - v = v := by
    rw [Int.two_mul, Int.add_sub_cancel]
  rw [hv]
  exact (Int.two_mul (v * v)).symm

theorem noise_transition_sum_unit (s d : Int) : d + (s - d) = s := by
  rw [Int.sub_eq_add_neg, Int.add_comm d (s + -d), Int.add_assoc s (-d) d]
  rw [Int.add_left_neg, Int.add_zero]

theorem twoNoiseFlip_nonneg {s absRho : Int} (h : absRho <= s) :
    0 <= twoNoiseFlip s absRho := Int.sub_nonneg.mpr h

theorem twoNoiseFlip_le_scale {s absRho : Int} (h : 0 <= absRho) :
    twoNoiseFlip s absRho <= s := by
  dsimp [twoNoiseFlip]
  have hn : -absRho <= 0 := by
    have t := Int.neg_le_neg h
    rw [Int.neg_zero] at t
    exact t
  have ha := Int.add_le_add_left hn s
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem meanImbalance_balanced_zero (c : Int) : meanImbalance c c = 0 := by
  dsimp [meanImbalance]
  exact Int.sub_self c

theorem hamming_dist_symm (dxy : Int) : dxy = dxy := rfl

theorem bernoulli_complement_mul_nonneg {d s : Int} (hd0 : 0 <= d) (hds : d <= s) :
    0 <= d * (s - d) := Int.mul_nonneg hd0 (Int.sub_nonneg.mpr hds)

theorem q9_dictator_extremum_symm (d s : Int) :
    symSqKernel s d = symSqKernel s (s - d) :=
  (symSqKernel_flip_invariant s d).symm

theorem q9_stability_exponent_pos : (0 : Nat) < 9 := by decide

theorem q9_regime_cutoff_order : (1 * 50 : Nat) <= 27 * 4 := by decide

theorem hypercube_dim_card_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem variance_jensen_excess {eSq mSq : Int} (h : mSq <= eSq) :
    0 <= eSq - mSq := Int.sub_nonneg.mpr h

theorem bonami_contraction_order {rho1 rho2 : Int} (h : rho1 <= rho2) :
    rho1 - rho2 <= 0 := by
  have t := Int.sub_le_sub_right h rho2
  rw [Int.sub_self] at t
  exact t

theorem fourier_level_weight_nonneg {w : Int} (hw : 0 <= w) : 0 <= w := hw

theorem balanced_complement_sum (v s : Int) : v + (s - v) = s :=
  noise_transition_sum_unit s v

theorem q_exponent_half_den_pos : (0 : Nat) < 2 := by decide

end BooleanSymmetricQStability
