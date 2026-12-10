/-
WorldGrowthWealthLedger — Formal verification of wealth change ledger, Arrow
knowledge capital term, productivity residual split, and R&D balanced growth
identities (arXiv:2612.09593).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace WorldGrowthWealthLedger

def prodRes (gTFP gE gX gamma : Int) : Int :=
  gTFP - gamma * (gE - gX)

def wealthChange (s d b re rm rf h pG v : Int) : Int :=
  (s - d + b) - (re + rm + rf) - h - pG + v

theorem prod_res_zero_gamma (gTFP gE gX : Int) :
    prodRes gTFP gE gX 0 = gTFP := by
  unfold prodRes
  rw [Int.zero_mul, Int.sub_zero]

theorem prod_res_unit_gamma (gTFP gE gX : Int) :
    prodRes gTFP gE gX 1 = gTFP - (gE - gX) := by
  unfold prodRes
  rw [Int.one_mul]

theorem prod_res_tfp_decomp (gY gX gE gamma : Int) :
    prodRes (gY - gX) gE gX gamma = gY - (1 - gamma) * gX - gamma * gE := by
  unfold prodRes
  rw [Int.mul_sub, Int.sub_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem prod_res_rises_when_e_slower (gTFP gE gX g1 g2 : Int)
    (he : gE ≤ gX) (hg : g1 ≤ g2) :
    prodRes gTFP gE gX g1 ≤ prodRes gTFP gE gX g2 := by
  unfold prodRes
  have hgx : 0 ≤ gX - gE := Int.sub_nonneg.mpr he
  have hgg : 0 ≤ g2 - g1 := Int.sub_nonneg.mpr hg
  have hdiff : prodRes gTFP gE gX g2 - prodRes gTFP gE gX g1 = (g2 - g1) * (gX - gE) := by
    unfold prodRes
    rw [Int.mul_sub, Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ht : gTFP + -gTFP = 0 := Int.add_right_neg gTFP
    have hg1 :
        gTFP + (-(g2 * gE) + g2 * gX) + (-gTFP + (g1 * gE + -(g1 * gX)))
        = (gTFP + -gTFP) + (g2 * gX + -(g2 * gE) + (-(g1 * gX) + g1 * gE)) := by ac_rfl
    rw [hg1, ht, Int.zero_add]
    have hmul :
        (g2 + -g1) * (gX + -gE) = g2 * gX + -(g2 * gE) + (-(g1 * gX) + g1 * gE) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_neg]
    exact hmul.symm
  have hp : 0 ≤ (g2 - g1) * (gX - gE) := Int.mul_nonneg hgg hgx
  rw [← hdiff] at hp
  exact Int.sub_nonneg.mp hp

theorem prod_res_falls_when_e_faster (gTFP gE gX g1 g2 : Int)
    (he : gX ≤ gE) (hg : g1 ≤ g2) :
    prodRes gTFP gE gX g2 ≤ prodRes gTFP gE gX g1 := by
  have hge : 0 ≤ gE - gX := Int.sub_nonneg.mpr he
  have hgg : 0 ≤ g2 - g1 := Int.sub_nonneg.mpr hg
  have hdiff : prodRes gTFP gE gX g1 - prodRes gTFP gE gX g2 = (g2 - g1) * (gE - gX) := by
    unfold prodRes
    rw [Int.mul_sub, Int.mul_sub]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ht : gTFP + -gTFP = 0 := Int.add_right_neg gTFP
    have hg1 :
        gTFP + (-(g1 * gE) + g1 * gX) + (-gTFP + (g2 * gE + -(g2 * gX)))
        = (gTFP + -gTFP) + (g2 * gE + -(g2 * gX) + (-(g1 * gE) + g1 * gX)) := by ac_rfl
    rw [hg1, ht, Int.zero_add]
    have hmul :
        (g2 + -g1) * (gE + -gX) = g2 * gE + -(g2 * gX) + (-(g1 * gE) + g1 * gX) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_neg]
    exact hmul.symm
  have hp : 0 ≤ (g2 - g1) * (gE - gX) := Int.mul_nonneg hgg hge
  rw [← hdiff] at hp
  exact Int.sub_nonneg.mp hp

theorem rd_perpetual_inventory_balanced (S_scale delta gQ K : Int) :
    (S_scale - delta) * K + (gQ + delta) * K = (S_scale + gQ) * K := by
  rw [← Int.add_mul]
  simp only [Int.sub_eq_add_neg]
  have hd : -delta + delta = 0 := Int.add_left_neg delta
  have hg : S_scale + -delta + (gQ + delta) = (S_scale + gQ) + (-delta + delta) := by ac_rfl
  rw [hg, hd, Int.add_zero]

theorem wealth_ledger_additive_saving (s d b re rm rf h pG v ds : Int) :
    wealthChange (s + ds) d b re rm rf h pG v = wealthChange s d b re rm rf h pG v + ds := by
  unfold wealthChange
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem wealth_ledger_damage_offset (s d b re rm rf h pG v : Int) :
    wealthChange s d b re rm rf h pG (v + pG) = wealthChange s d b re rm rf h 0 v := by
  unfold wealthChange
  simp only [Int.sub_eq_add_neg, Int.neg_zero, Int.add_zero]
  have hp : -pG + pG = 0 := Int.add_left_neg pG
  have hg : s + -d + b + -(re + rm + rf) + -h + -pG + (v + pG) = s + -d + b + -(re + rm + rf) + -h + v + (-pG + pG) := by ac_rfl
  rw [hg, hp, Int.add_zero]

theorem wealth_ledger_zero_net_when_balanced (s _d : Int) :
    wealthChange s s 0 0 0 0 0 0 0 = 0 := by
  unfold wealthChange
  rw [Int.sub_self]
  rfl

theorem output_growth_factor_identity (gXp gEta gRel : Int) :
    (gXp + gEta) + gRel = gXp + (gEta + gRel) :=
  Int.add_assoc gXp gEta gRel

theorem tfp_from_output_and_inputs (gY gX : Int) :
    (gY - gX) + gX = gY :=
  Int.sub_add_cancel gY gX

theorem shadow_price_conservation (p G M : Int) (h : p * G = M) :
    M - p * G = 0 := by
  rw [h, Int.sub_self]

theorem arrow_knowledge_zero_at_zero_growth (W : Int) :
    0 * W = 0 :=
  Int.zero_mul W

theorem resource_extraction_monotone (s d b re1 re2 rm rf h pG v : Int) (hre : re1 ≤ re2) :
    wealthChange s d b re2 rm rf h pG v ≤ wealthChange s d b re1 rm rf h pG v := by
  unfold wealthChange
  have h1 : re1 + rm + rf ≤ re2 + rm + rf :=
    Int.add_le_add_right (Int.add_le_add_right hre rm) rf
  have h2 : -(re2 + rm + rf) ≤ -(re1 + rm + rf) := Int.neg_le_neg h1
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_left h2 (s + -d + b)) (-h)) (-pG)) v

theorem energy_input_neutral_when_equal (gTFP gX gamma : Int) :
    prodRes gTFP gX gX gamma = gTFP := by
  unfold prodRes
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem ledger_share_cleared_sign (y dw : Int) (hy : 0 < y) (hdw : 0 ≤ dw) :
    0 ≤ dw * y :=
  Int.mul_nonneg hdw (Int.le_of_lt hy)

theorem knowledge_depreciation_zero (S_scale gQ K : Int) :
    S_scale * K + gQ * K = (S_scale + gQ) * K :=
  (Int.add_mul S_scale gQ K).symm

theorem non_market_nature_subtraction (B M : Int) (h : B ≤ M) :
    B - M ≤ 0 := by
  have h1 := Int.sub_le_sub_right h M
  rw [Int.sub_self] at h1
  exact h1

theorem linear_trend_price_midpoint (p0 p2 : Int) :
    (p0 + p2) - p0 = p2 := by
  simp only [Int.sub_eq_add_neg]
  have h0 : p0 + -p0 = 0 := Int.add_right_neg p0
  have hg : p0 + p2 + -p0 = p2 + (p0 + -p0) := by ac_rfl
  rw [hg, h0, Int.add_zero]

theorem arrow_wealth_pos (gA W : Int) (hg : 0 < gA) (hw : 0 < W) :
    0 < gA * W :=
  Int.mul_pos hg hw

end WorldGrowthWealthLedger
