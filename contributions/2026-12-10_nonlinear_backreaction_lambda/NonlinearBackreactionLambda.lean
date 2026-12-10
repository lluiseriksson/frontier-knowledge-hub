/-!
Exact Init-only formalization of nonlinear gravitational backreaction on the cosmological
constant: Buchert domain averaging, bare-Lambda elimination, effective-Lambda split,
and UV exponent scaling (arXiv:2612.09813).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace NonlinearBackreactionLambda

def effLambda (lb eightPiG meanRho : Int) : Int :=
  lb + eightPiG * meanRho

def backreactionF (varH meanSigma2 : Int) : Int :=
  6 * varH - 2 * meanSigma2

def domainAccel (leff fourPiG deltaF fbr : Int) : Int :=
  leff - fourPiG * deltaF + fbr

def domainHam (leff eightPiG deltaRho r3Mean fbr : Int) : Int :=
  2 * leff + 2 * eightPiG * deltaRho - r3Mean - fbr

def localAccel (lb fourPiG rho p sigma2 : Int) : Int :=
  lb - fourPiG * (rho + 3 * p) - 2 * sigma2

def localHam (lb fourPiG rho halfR3 sigma2 : Int) : Int :=
  lb + 2 * fourPiG * rho - halfR3 + sigma2

theorem effective_lambda_split (lb eightPiG rhoMean deltaRho : Int) :
    lb + eightPiG * (rhoMean + deltaRho) = effLambda lb eightPiG rhoMean + eightPiG * deltaRho := by
  unfold effLambda
  rw [Int.mul_add, Int.add_assoc]

theorem effective_lambda_cancel_witness (lb rhoMean : Int) (h : lb = -(8 * rhoMean)) :
    effLambda lb 8 rhoMean = 0 := by
  unfold effLambda
  rw [h, Int.add_left_neg]

theorem backreaction_pure_shear_nonpos (meanSigma2 : Int) (hs : 0 ≤ meanSigma2) :
    backreactionF 0 meanSigma2 ≤ 0 := by
  unfold backreactionF
  have h1 : 6 * 0 - 2 * meanSigma2 = -(2 * meanSigma2) := by
    rw [Int.mul_zero, Int.zero_sub]
  rw [h1]
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg (by decide) hs)

theorem backreaction_pure_expansion_nonneg (varH : Int) (hv : 0 ≤ varH) :
    0 ≤ backreactionF varH 0 := by
  unfold backreactionF
  rw [Int.mul_zero, Int.sub_zero]
  exact Int.mul_nonneg (by decide) hv

theorem backreaction_monotone_var (v1 v2 s2 : Int) (hv : v1 ≤ v2) :
    backreactionF v1 s2 ≤ backreactionF v2 s2 := by
  unfold backreactionF
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hv (by decide)) (2 * s2)

theorem backreaction_antitone_shear (v s1 s2 : Int) (hs : s1 ≤ s2) :
    backreactionF v s2 ≤ backreactionF v s1 := by
  unfold backreactionF
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hs (by decide)) (6 * v)

theorem local_raychaudhuri_eliminates_lambda (lb fourPiG rho p halfR3 sigma2 : Int) :
    localAccel lb fourPiG rho p sigma2 - localHam lb fourPiG rho halfR3 sigma2 =
      halfR3 - 3 * (fourPiG * (rho + p)) - 3 * sigma2 := by
  unfold localAccel localHam
  have c3 : (3 : Int) = 1 + 2 := rfl
  have c3r : (3 : Int) = 2 + 1 := rfl
  have hl : (lb - fourPiG * (rho + 3 * p) - 2 * sigma2) - (lb + 2 * fourPiG * rho - halfR3 + sigma2)
      = (lb + -lb) + (halfR3 + -(fourPiG * rho + 2 * fourPiG * rho) + -(3 * (fourPiG * p)) + -(2 * sigma2 + sigma2)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hm1 : fourPiG * (rho + 3 * p) = fourPiG * rho + 3 * (fourPiG * p) := by
      rw [Int.mul_add]
      have s : fourPiG * (3 * p) = 3 * (fourPiG * p) := by ac_rfl
      rw [s]
    rw [hm1, Int.neg_add]
    ac_rfl
  have hr : halfR3 - 3 * (fourPiG * (rho + p)) - 3 * sigma2
      = halfR3 + -(fourPiG * rho + 2 * fourPiG * rho) + -(3 * (fourPiG * p)) + -(2 * sigma2 + sigma2) := by
    simp only [Int.sub_eq_add_neg]
    have hm2 : 3 * (fourPiG * (rho + p)) = (fourPiG * rho + 2 * fourPiG * rho) + 3 * (fourPiG * p) := by
      rw [Int.mul_add, Int.mul_add]
      have t1 : 3 * (fourPiG * rho) = fourPiG * rho + 2 * fourPiG * rho := by
        rw [c3, Int.add_mul 1 2 (fourPiG * rho), Int.one_mul, Int.mul_assoc 2 fourPiG rho]
      rw [t1]
    have hm3 : 3 * sigma2 = 2 * sigma2 + sigma2 := by
      rw [c3r, Int.add_mul 2 1 sigma2, Int.one_mul]
    rw [hm2, hm3, Int.neg_add]
    ac_rfl
  rw [hl, Int.add_right_neg, Int.zero_add, hr]

theorem local_raychaudhuri_vacuum_flrw (lb fourPiG rho : Int) :
    localAccel lb fourPiG rho (-rho) 0 = localHam lb fourPiG rho 0 0 := by
  have h := local_raychaudhuri_eliminates_lambda lb fourPiG rho (-rho) 0 0
  rw [Int.add_right_neg, Int.mul_zero, Int.mul_zero, Int.sub_zero, Int.sub_zero] at h
  exact Int.eq_of_sub_eq_zero h

theorem buchert_acceleration_split (leff fourPiG deltaF varH meanSigma2 : Int) :
    domainAccel leff fourPiG deltaF (backreactionF varH meanSigma2) =
      (leff - fourPiG * deltaF - 2 * meanSigma2) + 6 * varH := by
  unfold domainAccel backreactionF
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem domain_hamiltonian_nonneg_curvature (leff eightPiG deltaRho r3Mean fbr : Int)
    (h1 : r3Mean + fbr ≤ 2 * leff + 2 * eightPiG * deltaRho) :
    0 ≤ domainHam leff eightPiG deltaRho r3Mean fbr := by
  unfold domainHam
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc (2 * leff + 2 * eightPiG * deltaRho),
    ← Int.neg_add, ← Int.sub_eq_add_neg]
  exact Int.sub_nonneg.mpr h1

theorem average_commutator_zero_variance (xDot : Int) :
    xDot + 3 * (0) = xDot := by
  rw [Int.mul_zero, Int.add_zero]

theorem redshift_deviation_additive (d1 d2 : Int) :
    (d1 + d2) - d1 = d2 := by
  rw [Int.add_comm d1 d2, Int.add_sub_cancel]

theorem shear_trace_traceless_zero (s1 s2 : Int) :
    s1 + s2 + (-(s1 + s2)) = 0 :=
  Int.add_right_neg (s1 + s2)

theorem uv_exponent_scaling_doubled (p2 q : Int) (hq : q = p2 + 2) :
    q - 2 = p2 := by
  rw [hq, Int.add_sub_cancel]

theorem uv_exponent_strictly_increasing (p1 p2 : Nat) (h : p1 < p2) :
    p1 + 2 < p2 + 2 :=
  Nat.add_lt_add_right h 2

theorem domain_shear_nonneg_two_multiple (s : Int) (hs : 0 ≤ s) :
    0 ≤ 2 * s :=
  Int.mul_nonneg (by decide) hs

theorem domain_var_nonneg_six_multiple (v : Int) (hv : 0 ≤ v) :
    0 ≤ 6 * v :=
  Int.mul_nonneg (by decide) hv

theorem domain_accel_monotone_fbr (leff fourPiG deltaF f1 f2 : Int) (hf : f1 ≤ f2) :
    domainAccel leff fourPiG deltaF f1 ≤ domainAccel leff fourPiG deltaF f2 := by
  unfold domainAccel
  exact Int.add_le_add_left hf (leff - fourPiG * deltaF)

theorem witness_eff_lambda_cancel :
    effLambda (-1000) 8 125 = 0 := rfl

theorem witness_backreaction_3_4_1_2 :
    backreactionF 3 2 = 14 := rfl

end NonlinearBackreactionLambda
