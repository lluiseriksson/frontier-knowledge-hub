/-
  arXiv:2612.10937 — JudgeFolio Cantelli Tail & Precision-Weighted Portfolio Identities
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace JudgeFolioCantelliPortfolio

def cantelliNum (sigSq : Int) : Int := sigSq

def cantelliDen (sigSq mu h : Int) : Int := sigSq + (mu - h) * (mu - h)

def postNum (muHat mu0 pJ p0 : Int) : Int := muHat * pJ + mu0 * p0

def tiltWeight2 (p lam z1 z2 : Int) : Int := p + lam * (z1 + z2)

def icDenSq (gam a b : Int) : Int := 1 + gam * gam + 2 * gam * a * b

theorem jf_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem cantelliNum_le_den (sigSq mu h : Int) :
    cantelliNum sigSq <= cantelliDen sigSq mu h := by
  unfold cantelliNum cantelliDen
  have hadd := Int.add_le_add_left (jf_sq_nonneg (mu - h)) sigSq
  rw [Int.add_zero] at hadd
  exact hadd

theorem cantelliDen_nonneg {sigSq : Int} (hs : 0 <= sigSq) (mu h : Int) :
    0 <= cantelliDen sigSq mu h :=
  Int.add_nonneg hs (jf_sq_nonneg (mu - h))

theorem cantelliDen_pos {sigSq : Int} (hs : 0 < sigSq) (mu h : Int) :
    0 < cantelliDen sigSq mu h :=
  Int.lt_of_lt_of_le hs (cantelliNum_le_den sigSq mu h)

theorem cantelliDen_eq_at_mean (sigSq mu : Int) :
    cantelliDen sigSq mu mu = sigSq := by
  unfold cantelliDen
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem cantelliDen_shift (sigSq mu h c : Int) :
    cantelliDen sigSq (mu + c) (h + c) = cantelliDen sigSq mu h := by
  unfold cantelliDen
  have hd : (mu + c) - (h + c) = mu - h := by
    rw [@Int.sub_eq_add_neg (mu + c) (h + c), @Int.neg_add h c]
    rw [Int.add_assoc mu c (-h + -c), Int.add_comm c (-h + -c)]
    rw [Int.add_assoc (-h) (-c) c, Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg mu h]
  rw [hd]

theorem cantelliDen_symm_mean (sigSq mu h : Int) :
    cantelliDen sigSq h mu = cantelliDen sigSq mu h := by
  unfold cantelliDen
  have hn : h - mu = -(mu - h) := by
    rw [@Int.sub_eq_add_neg h mu, @Int.sub_eq_add_neg mu h, @Int.neg_add mu (-h), Int.neg_neg]
    rw [Int.add_comm (-mu) h]
  rw [hn, Int.neg_mul_neg]

theorem postNum_ge_min {lo muHat mu0 pJ p0 : Int}
    (hpJ : 0 <= pJ) (hp0 : 0 <= p0) (h1 : lo <= muHat) (h2 : lo <= mu0) :
    lo * (pJ + p0) <= postNum muHat mu0 pJ p0 := by
  unfold postNum
  rw [Int.mul_add lo pJ p0]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hpJ) (Int.mul_le_mul_of_nonneg_right h2 hp0)

theorem postNum_le_max {hi muHat mu0 pJ p0 : Int}
    (hpJ : 0 <= pJ) (hp0 : 0 <= p0) (h1 : muHat <= hi) (h2 : mu0 <= hi) :
    postNum muHat mu0 pJ p0 <= hi * (pJ + p0) := by
  unfold postNum
  rw [Int.mul_add hi pJ p0]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hpJ) (Int.mul_le_mul_of_nonneg_right h2 hp0)

theorem postNum_equal_means (m pJ p0 : Int) : postNum m m pJ p0 = m * (pJ + p0) := by
  unfold postNum
  rw [<- Int.mul_add m pJ p0]

theorem postNum_zero_prior (muHat mu0 pJ : Int) : postNum muHat mu0 pJ 0 = muHat * pJ := by
  unfold postNum
  rw [Int.mul_zero, Int.add_zero]

theorem postNum_zero_sample (muHat mu0 p0 : Int) : postNum muHat mu0 0 p0 = mu0 * p0 := by
  unfold postNum
  rw [Int.mul_zero, Int.zero_add]

theorem postNum_shift (muHat mu0 pJ p0 c : Int) :
    postNum (muHat + c) (mu0 + c) pJ p0 = postNum muHat mu0 pJ p0 + c * (pJ + p0) := by
  unfold postNum
  rw [Int.add_mul muHat c pJ, Int.add_mul mu0 c p0, Int.mul_add c pJ p0]
  rw [Int.add_assoc (muHat * pJ) (c * pJ) (mu0 * p0 + c * p0)]
  rw [Int.add_comm (c * pJ) (mu0 * p0 + c * p0), Int.add_assoc (mu0 * p0) (c * p0) (c * pJ)]
  rw [Int.add_comm (c * p0) (c * pJ), <- Int.add_assoc (muHat * pJ) (mu0 * p0) (c * pJ + c * p0)]

theorem tiltWeight2_conserved {p lam z1 z2 : Int} (hz : z1 + z2 = 0) :
    tiltWeight2 p lam z1 z2 = p := by
  unfold tiltWeight2
  rw [hz, Int.mul_zero, Int.add_zero]

theorem tiltWeight2_zero_lam (p z1 z2 : Int) : tiltWeight2 p 0 z1 z2 = p := by
  unfold tiltWeight2
  rw [Int.zero_mul, Int.add_zero]

theorem tiltWeight2_pair_sum (p lam z : Int) : tiltWeight2 p lam z (-z) = p :=
  tiltWeight2_conserved (Int.add_right_neg z)

theorem icDenSq_zero_gam (a b : Int) : icDenSq 0 a b = 1 := by
  unfold icDenSq
  rw [Int.zero_mul, Int.add_zero, Int.mul_zero, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem icDenSq_zero_corr (gam b : Int) : icDenSq gam 0 b = 1 + gam * gam := by
  unfold icDenSq
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem icDenSq_flip_both (gam a b : Int) : icDenSq gam (-a) (-b) = icDenSq gam a b := by
  unfold icDenSq
  rw [Int.mul_assoc (2 * gam) (-a) (-b), Int.neg_mul_neg, <- Int.mul_assoc (2 * gam) a b]

theorem icDenSq_unit_pos_nonneg {gam : Int} : 0 <= icDenSq gam 1 1 := by
  unfold icDenSq
  have hf : 1 + gam * gam + 2 * gam * 1 * 1 = (1 + gam) * (1 + gam) := by
    rw [Int.mul_one, Int.mul_one, Int.add_mul 1 gam (1 + gam), Int.one_mul, Int.mul_add gam 1 gam, Int.mul_one]
    rw [Int.add_assoc 1 gam (gam + gam * gam), <- Int.add_assoc gam gam (gam * gam), <- Int.two_mul gam]
    rw [Int.add_comm (2 * gam) (gam * gam), <- Int.add_assoc 1 (gam * gam) (2 * gam)]
  rw [hf]
  exact jf_sq_nonneg (1 + gam)

end JudgeFolioCantelliPortfolio
