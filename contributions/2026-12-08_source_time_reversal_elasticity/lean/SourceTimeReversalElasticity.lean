namespace SourceTimeReversalElasticity

def denomSymbol (gSq oneMinusPhiSq : Int) : Int := gSq + oneMinusPhiSq

def cpNum (lam mu : Int) : Int := lam + 2 * mu

def csNum (mu : Int) : Int := mu

def lameDiff (lam mu : Int) : Int := cpNum lam mu - csNum mu

theorem denom_ge_g_sq (gSq oneMinusPhiSq : Int) (hp : 0 ≤ oneMinusPhiSq) :
    gSq ≤ denomSymbol gSq oneMinusPhiSq := by
  unfold denomSymbol
  exact Int.le_add_of_nonneg_right hp

theorem denom_ge_phi_sq (gSq oneMinusPhiSq : Int) (hg : 0 ≤ gSq) :
    oneMinusPhiSq ≤ denomSymbol gSq oneMinusPhiSq := by
  unfold denomSymbol
  exact Int.le_add_of_nonneg_left hg

theorem denom_pos_of_pos_low (gSq phiSq : Int) (hg : 0 < gSq) (hp : 0 ≤ phiSq) :
    0 < denomSymbol gSq phiSq := by
  unfold denomSymbol
  exact Int.add_pos_of_pos_of_nonneg hg hp

theorem denom_pos_of_pos_high (gSq phiSq : Int) (hg : 0 ≤ gSq) (hp : 0 < phiSq) :
    0 < denomSymbol gSq phiSq := by
  unfold denomSymbol
  exact Int.add_pos_of_nonneg_of_pos hg hp

theorem denom_lower_min_bound (gSq phiSq c : Int)
    (h : c ≤ gSq ∨ c ≤ phiSq) (hg : 0 ≤ gSq) (hp : 0 ≤ phiSq) :
    c ≤ denomSymbol gSq phiSq := by
  cases h with
  | inl hc => exact Int.le_trans hc (denom_ge_g_sq gSq phiSq hp)
  | inr hc => exact Int.le_trans hc (denom_ge_phi_sq gSq phiSq hg)

theorem lame_diff_eq (lam mu : Int) :
    lameDiff lam mu = lam + mu := by
  unfold lameDiff cpNum csNum
  rw [Int.two_mul mu, ← Int.add_assoc lam mu mu, Int.add_sub_cancel]

theorem cp_gt_cs (lam mu : Int) (hl : 0 ≤ lam) (hm : 0 < mu) :
    csNum mu < cpNum lam mu := by
  unfold cpNum csNum
  have h0 : 0 < lam + mu := Int.add_pos_of_nonneg_of_pos hl hm
  rw [Int.two_mul mu, ← Int.add_assoc lam mu mu]
  exact Int.lt_add_of_pos_left mu h0

theorem cp_ge_two_cs (lam mu : Int) (hl : 0 ≤ lam) :
    2 * csNum mu ≤ cpNum lam mu := by
  unfold cpNum csNum
  exact Int.le_add_of_nonneg_left hl

theorem cp_pos_when_lame_pos (lam mu : Int) (hl : 0 ≤ lam) (hm : 0 < mu) :
    0 < cpNum lam mu := Int.lt_trans hm (cp_gt_cs lam mu hl hm)

theorem mollifier_rational_gap (x : Int) (hx : 0 ≤ x) :
    0 ≤ x * x := by
  exact Int.mul_nonneg hx hx

theorem mollifier_denom_gt_one (x : Int) (hx : 0 < x) :
    1 < 1 + x := Int.lt_add_of_pos_right 1 hx

theorem beta_monotone_scale (b1 b2 w : Int) (hb : b1 ≤ b2) (hw : 0 ≤ w) :
    b1 * w ≤ b2 * w := Int.mul_le_mul_of_nonneg_right hb hw

theorem strong_convexity_half_pos (c : Int) (hc : 0 < c) :
    0 < 2 * c := Int.mul_pos (by decide : (0 : Int) < 2) hc

theorem gamma0_quarter_pos (g : Int) (hg : 0 < g) :
    0 < g * g := Int.mul_pos hg hg

theorem spectrum_adj_self_nonneg (a : Int) (ha : 0 ≤ a) :
    0 ≤ a * a := Int.mul_nonneg ha ha

theorem plancherel_scale_ratio : (2 : Nat) * 3 = 6 := by rfl

theorem filter_numer_nonneg (g phi : Int) (hg : 0 ≤ g) (hp : 0 ≤ phi) :
    0 ≤ g * phi := Int.mul_nonneg hg hp

theorem stability_energy_sum (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem elastic_dim_3_lame_check : cpNum 3 2 = 7 := by rfl

theorem elastic_dim_3_shear_diff : lameDiff 3 2 = 5 := by rfl

end SourceTimeReversalElasticity
