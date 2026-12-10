-- Constructive Init-only formalization for arXiv:2612.09869 (5D CCLP AdS Black Hole)

namespace CCLPFiveDBH

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

def chiTilde (a2 b2 mu1 mu2 : Int) : Int := a2 * mu2 + b2 * mu1

def deltaTheta (lam a2 b2 mu1 mu2 : Int) : Int := 1 + lam * chiTilde a2 b2 mu1 mu2

def xiFactor (lam a2 : Int) : Int := 1 + lam * a2

def wNumer (lam a2 b2 mu1 mu2 : Int) : Int :=
  mu1 * xiFactor lam b2 + mu2 * xiFactor lam a2

theorem cclp_W_identity (lam a2 b2 mu1 mu2 : Int) (hsum : mu1 + mu2 = 1) :
    wNumer lam a2 b2 mu1 mu2 = deltaTheta lam a2 b2 mu1 mu2 := by
  dsimp [wNumer, xiFactor, deltaTheta, chiTilde]
  rw [Int.mul_add, Int.mul_one, Int.mul_add, Int.mul_one, Int.mul_add]
  have hs : mu1 + mu1 * (lam * b2) + (mu2 + mu2 * (lam * a2)) =
      (mu1 + mu2) + (lam * (a2 * mu2) + lam * (b2 * mu1)) := by ac_rfl
  rw [hs, hsum]

theorem chiTilde_symm (a2 b2 mu1 mu2 : Int) :
    chiTilde a2 b2 mu1 mu2 = chiTilde b2 a2 mu2 mu1 := by
  dsimp [chiTilde]
  ac_rfl

theorem chiTilde_isotropic (c mu1 mu2 : Int) (hsum : mu1 + mu2 = 1) :
    chiTilde c c mu1 mu2 = c := by
  dsimp [chiTilde]
  rw [← Int.mul_add, Int.add_comm mu2 mu1, hsum, Int.mul_one]

theorem chiTilde_nonneg (a2 b2 mu1 mu2 : Int)
    (ha : 0 <= a2) (hb : 0 <= b2) (h1 : 0 <= mu1) (h2 : 0 <= mu2) :
    0 <= chiTilde a2 b2 mu1 mu2 := by
  dsimp [chiTilde]
  exact Int.add_nonneg (Int.mul_nonneg ha h2) (Int.mul_nonneg hb h1)

theorem deltaTheta_isotropic (lam c mu1 mu2 : Int) (hsum : mu1 + mu2 = 1) :
    deltaTheta lam c c mu1 mu2 = xiFactor lam c := by
  dsimp [deltaTheta, xiFactor]
  rw [chiTilde_isotropic c mu1 mu2 hsum]

theorem xiFactor_nonpos_lam_bound (lam a2 : Int) (h : lam * a2 <= 0) :
    xiFactor lam a2 <= 1 := by
  dsimp [xiFactor]
  have h1 := Int.add_le_add_left h 1
  rw [Int.add_zero] at h1
  exact h1

theorem deltaTheta_ads_le_one (g a b mu1 mu2 : Int) (h1 : 0 <= mu1) (h2 : 0 <= mu2) :
    deltaTheta (-(g * g)) (a * a) (b * b) mu1 mu2 <= 1 := by
  dsimp [deltaTheta, chiTilde]
  have hchi : 0 <= a * a * mu2 + b * b * mu1 :=
    Int.add_nonneg (Int.mul_nonneg (sq_nonneg a) h2) (Int.mul_nonneg (sq_nonneg b) h1)
  have hnn : 0 <= (g * g) * (a * a * mu2 + b * b * mu1) :=
    Int.mul_nonneg (sq_nonneg g) hchi
  have hle : 1 + -((g * g) * (a * a * mu2 + b * b * mu1)) <= 1 + 0 :=
    Int.add_le_add_left (Int.neg_nonpos_of_nonneg hnn) 1
  rw [Int.neg_mul, Int.add_zero] at *
  exact hle

def metricVNumer (g2 r2 a2 b2 : Int) : Int := (1 + g2 * r2) * (r2 + a2) * (r2 + b2)

theorem metricVNumer_isotropic (g2 r2 : Int) :
    metricVNumer g2 r2 0 0 = (1 + g2 * r2) * (r2 * r2) := by
  dsimp [metricVNumer]
  rw [Int.add_zero, Int.mul_assoc]

theorem metricVNumer_symm (g2 r2 a2 b2 : Int) :
    metricVNumer g2 r2 a2 b2 = metricVNumer g2 r2 b2 a2 := by
  dsimp [metricVNumer]
  rw [Int.mul_assoc, Int.mul_comm (r2 + a2) (r2 + b2), ← Int.mul_assoc]

def horizonScaled (g2 r2 a2 b2 M q a b : Int) : Int :=
  metricVNumer g2 r2 a2 b2 - 2 * M * r2 + q * (q + 2 * a * b)

theorem horizonScaled_static_zero (g2 r2 M q : Int) :
    horizonScaled g2 r2 0 0 M q 0 0 = (1 + g2 * r2) * (r2 * r2) - 2 * M * r2 + q * q := by
  dsimp [horizonScaled]
  simp only [metricVNumer_isotropic, Int.add_zero]

theorem horizonScaled_symm_params (g2 r2 a b M q : Int) :
    horizonScaled g2 r2 (a * a) (b * b) M q a b =
      horizonScaled g2 r2 (b * b) (a * a) M q b a := by
  dsimp [horizonScaled]
  have hab : 2 * a * b = 2 * b * a := by ac_rfl
  rw [metricVNumer_symm, hab]

def fScaled (M g2 a b q rho2 : Int) : Int :=
  (2 * M + 2 * g2 * a * b * q) * rho2 - q * q

theorem fScaled_zero_charge (M g2 a b rho2 : Int) :
    fScaled M g2 a b 0 rho2 = 2 * M * rho2 := by
  dsimp [fScaled]
  simp only [Int.mul_zero, Int.add_zero, Int.sub_zero]

theorem fScaled_symm_spin (M g2 a b q rho2 : Int) :
    fScaled M g2 a b q rho2 = fScaled M g2 b a q rho2 := by
  dsimp [fScaled]
  have hab : 2 * g2 * a * b = 2 * g2 * b * a := by ac_rfl
  rw [hab]

theorem rho2_symm (r2 a2 b2 mu1 mu2 : Int) :
    r2 + chiTilde a2 b2 mu1 mu2 = r2 + chiTilde b2 a2 mu2 mu1 := by
  rw [chiTilde_symm]

theorem rho2_positive (r2 a2 b2 mu1 mu2 : Int)
    (hr : 0 < r2) (ha : 0 <= a2) (hb : 0 <= b2) (h1 : 0 <= mu1) (h2 : 0 <= mu2) :
    0 < r2 + chiTilde a2 b2 mu1 mu2 := by
  have hc := chiTilde_nonneg a2 b2 mu1 mu2 ha hb h1 h2
  have hsum := Int.add_lt_add_of_lt_of_le hr hc
  rw [Int.add_zero] at hsum
  exact hsum

theorem einstein_5d_trace_coeff : (6 : Int) - 5 * 1 = 1 := by decide

theorem einstein_5d_ricci_const : (-4 : Int) * 5 = -20 := by decide

theorem cclp_sample_w_match :
    wNumer (-1) 9 4 (-3) 4 = deltaTheta (-1) 9 4 (-3) 4 := by decide

theorem horizon_sample_eval :
    horizonScaled 1 4 1 1 2 1 1 1 = 112 := by decide

theorem frame_rot_shift_invariance (t p1 p2 la lb : Int) :
    (p1 - la * t) - (p2 - lb * t) = (p1 - p2) - (la - lb) * t := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul, Int.neg_add, Int.neg_neg]
  ac_rfl

#print axioms cclp_W_identity
#print axioms horizonScaled_symm_params
#print axioms deltaTheta_ads_le_one

end CCLPFiveDBH
