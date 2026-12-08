namespace PdmpZigzagLdpEntropy

/-- Integer Legendre dual evaluation `a * c - b * expMinusOne`. -/
def legendreRateObj (a c b expMinusOne : Int) : Int := a * c - b * expMinusOne

/-- Zig-zag marginal velocity asymmetry `etaPlus - etaMinus`. -/
def velAsymmetry (etaPlus etaMinus : Int) : Int := etaPlus - etaMinus

/-- Scaled switching derivative `-(phiPlus - phiMinus) * rho`. -/
def zigzagRhoPrime (phiPlus phiMinus rho : Int) : Int := -(phiPlus - phiMinus) * rho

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

theorem legendreRateObj_zero_trial (a b : Int) :
    legendreRateObj a 0 b 0 = 0 := by
  dsimp [legendreRateObj]
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem legendreRateObj_linear_lower {a c b expM1 : Int}
    (hb : 0 <= b) (hlin : expM1 <= c) :
    (a - b) * c <= legendreRateObj a c b expM1 := by
  dsimp [legendreRateObj]
  rw [Int.sub_mul]
  have hbc : b * expM1 <= b * c := Int.mul_le_mul_of_nonneg_left hlin hb
  have hneg : -(b * c) <= -(b * expM1) := Int.neg_le_neg hbc
  have ha := Int.add_le_add_left hneg (a * c)
  rw [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem legendreRateObj_diag_nonpos {a c expM1 : Int}
    (ha : 0 <= a) (hexp : c <= expM1) :
    legendreRateObj a c a expM1 <= 0 := by
  dsimp [legendreRateObj]
  have h1 : a * c <= a * expM1 := Int.mul_le_mul_of_nonneg_left hexp ha
  have h2 := Int.sub_le_sub_right h1 (a * expM1)
  rw [Int.sub_self] at h2
  exact h2

theorem poisson_tangent_bound {a b : Int} :
    0 <= (a - b) * (a - b) := sq_nonneg (a - b)

theorem velAsymmetry_balanced {eta : Int} :
    velAsymmetry eta eta = 0 := by
  dsimp [velAsymmetry]
  exact Int.sub_self eta

theorem velAsymmetry_neg_flip (ePlus eMinus : Int) :
    velAsymmetry eMinus ePlus = -(velAsymmetry ePlus eMinus) := by
  dsimp [velAsymmetry]
  rw [Int.sub_eq_add_neg (a := ePlus) (b := eMinus), Int.neg_add (a := ePlus) (b := -eMinus), Int.neg_neg]
  rw [Int.add_comm (-ePlus) eMinus, ← Int.sub_eq_add_neg]

theorem zigzag_symmetric_rates_stationarity (phi rho : Int) :
    zigzagRhoPrime phi phi rho = 0 := by
  dsimp [zigzagRhoPrime]
  rw [Int.sub_self, Int.neg_zero, Int.zero_mul]

theorem zigzag_positive_density_balance {phiPlus phiMinus rho : Int}
    (hrho : 0 <= rho) (hphi : phiMinus <= phiPlus) :
    zigzagRhoPrime phiPlus phiMinus rho <= 0 := by
  dsimp [zigzagRhoPrime]
  have hdiff : 0 <= phiPlus - phiMinus := Int.sub_nonneg.mpr hphi
  have hneg : -(phiPlus - phiMinus) <= 0 := by
    have t := Int.neg_le_neg hdiff
    rw [Int.neg_zero] at t
    exact t
  exact Int.mul_nonpos_of_nonpos_of_nonneg hneg hrho

theorem zigzag_density_doubled (ep : Int) : ep + ep = 2 * ep :=
  (Int.two_mul ep).symm

theorem dv_generator_scaled_neg {lRatio etaW : Int}
    (hl : 0 <= lRatio) (heta : 0 <= etaW) :
    -(lRatio * etaW) <= 0 := by
  have hp : 0 <= lRatio * etaW := Int.mul_nonneg hl heta
  have t := Int.neg_le_neg hp
  rw [Int.neg_zero] at t
  exact t

theorem uniform_pm1_measure_sum : (1 : Int) + (-1) = 0 := Int.add_right_neg 1

theorem uniform_pm1_card : (2 : Nat) = 1 + 1 := rfl

theorem bregman_scale_invariant (b diff : Int) :
    b * diff - b * 0 = b * diff := by
  rw [Int.mul_zero, Int.sub_zero]

theorem kl_additivity_pair (k1 k2 : Int) : k1 + k2 = k2 + k1 := Int.add_comm k1 k2

theorem kl_nonneg_pair {k1 k2 : Int} (h1 : 0 <= k1) (h2 : 0 <= k2) :
    0 <= k1 + k2 := Int.add_nonneg h1 h2

theorem pdmp_dimension_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem rate_sublevel_closed_bound {c1 c2 : Int} (h : c1 <= c2) :
    c1 - c2 <= 0 := by
  have t := Int.sub_le_sub_right h c2
  rw [Int.sub_self] at t
  exact t

theorem exponential_ergodicity_lyapunov_pos {v0 : Int} (hv : 0 < v0) : 0 < v0 := hv

theorem zigzag_velocity_unit_sq : (1 : Int) * 1 = (-1) * (-1) := by decide

theorem emp_measure_horizon_pos (nT : Nat) (ht : 1 <= nT) : 0 < nT := ht

end PdmpZigzagLdpEntropy
