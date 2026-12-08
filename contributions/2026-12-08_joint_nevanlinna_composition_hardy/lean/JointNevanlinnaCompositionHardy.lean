namespace JointNevanlinnaCompositionHardy

def prefactorScaled2 (p : Int) : Int := p * p

def h2NormSq (f0Sq n2 : Int) : Int := f0Sq + 2 * n2

def weightExp (p : Int) : Int := p - 2

def kernelExpNum (pt : Int) : Int := pt - 1

theorem hardy_stein_p2_prefactor : prefactorScaled2 2 = 4 := by rfl

theorem h2_norm_nonneg (f0Sq n2 : Int) (hf : 0 ≤ f0Sq) (hn : 0 ≤ n2) :
    0 ≤ h2NormSq f0Sq n2 := by
  unfold h2NormSq
  exact Int.add_nonneg hf (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hn)

theorem h2_nevanlinna_homog_p2 (s n2 : Int) :
    s * s * n2 = n2 * (s * s) := Int.mul_comm (s * s) n2

theorem weight_exp_nonneg_ge2 (p : Int) (hp : 2 ≤ p) :
    0 ≤ weightExp p := by
  unfold weightExp
  exact Int.sub_nonneg.mpr hp

theorem weight_exp_neg_lt2 (p : Int) (hp : p < 2) :
    weightExp p < 0 := by
  unfold weightExp
  have hs := Int.sub_lt_sub_right hp 2
  rw [Int.sub_self] at hs
  exact hs

theorem weight_exp_zero_at_2 : weightExp 2 = 0 := by rfl

theorem prefactor_ge_4_above_2 (p : Int) (hp : 2 ≤ p) :
    prefactorScaled2 2 ≤ prefactorScaled2 p := by
  unfold prefactorScaled2
  have h20 : (0 : Int) ≤ 2 := by decide
  have hp0 : 0 ≤ p := Int.le_trans h20 hp
  exact Int.mul_le_mul hp hp h20 hp0

theorem kernel_exp_pos (pt : Int) (h : 1 < pt) :
    0 < kernelExpNum pt := by
  unfold kernelExpNum
  exact Int.sub_pos.mpr h

theorem eval_at_0_le_norm (f0Sq n2 : Int) (hn : 0 ≤ n2) :
    f0Sq ≤ h2NormSq f0Sq n2 := by
  unfold h2NormSq
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hn)

theorem bergman_integral_coeff (k : Nat) (hk : 1 ≤ k) :
    0 < 4 * k * k := by
  have hk0 : 0 < k := hk
  exact Nat.mul_pos (Nat.mul_pos (by decide : 0 < 4) hk0) hk0

theorem parseval_factor_match : (2 : Nat) * 2 / 2 = 2 := by rfl

theorem h2_poly_sample1 : h2NormSq 9 5 = 19 := by rfl

theorem subhilbert_p3_2_gap : (3 : Int) - 4 < 0 := by decide

theorem mobius_disc_radius_pos (a2 b2 : Int) (h : a2 < b2) :
    0 < b2 - a2 := Int.sub_pos.mpr h

theorem nevanlinna_zero_const (f0Sq : Int) :
    h2NormSq f0Sq 0 = f0Sq := by
  unfold h2NormSq
  rw [Int.mul_zero, Int.add_zero]

theorem prefactor_symm (p : Int) :
    prefactorScaled2 (-p) = prefactorScaled2 p := by
  unfold prefactorScaled2
  exact Int.neg_mul_neg p p

theorem critical_boundary_p_eq_2 : (2 : Int) - 2 = 0 := by decide

theorem t_gt_inv_p_check (p t : Int) (h : 1 < p * t) :
    0 < p * t - 1 := Int.sub_pos.mpr h

theorem nevanlinna_add_nonneg (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem essential_norm_monotone (e1 e2 : Int) (h : e1 ≤ e2) :
    2 * e1 ≤ 2 * e2 := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 2)

end JointNevanlinnaCompositionHardy
