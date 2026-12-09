/-
  arXiv:2612.10816 — Massive GW-Background PTA Gram Determinantal & Auto-Correlation Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PtaMassiveGwGramBound

def gramDet (gBB gLL gBL : Int) : Int := gBB * gLL - gBL * gBL

def psdAmGmGap (sB gBB sL gLL : Int) : Int := sB * gBB + sL * gLL

def etaMargin (eta denom num : Int) : Int := eta * denom - num

def imagDisp (piA mu3 : Int) : Int := piA * mu3

theorem gw_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem gramDet_nonneg_of_cs {gBB gLL gBL : Int} (h : gBL * gBL <= gBB * gLL) :
    0 <= gramDet gBB gLL gBL := Int.sub_nonneg_of_le h

theorem gramDet_rank1 (a b : Int) : gramDet (a * a) (b * b) (a * b) = 0 := by
  unfold gramDet
  have h : (a * a) * (b * b) = (a * b) * (a * b) := by
    rw [Int.mul_assoc a a (b * b), Int.mul_comm a (b * b), Int.mul_assoc b b a, Int.mul_comm b a]
    rw [<- Int.mul_assoc a b (a * b)]
  rw [h, Int.sub_self]

theorem gramDet_zero_cross (gBB gLL : Int) : gramDet gBB gLL 0 = gBB * gLL := by
  unfold gramDet
  rw [Int.mul_zero, Int.sub_zero]

theorem gramDet_even_cross (gBB gLL gBL : Int) : gramDet gBB gLL (-gBL) = gramDet gBB gLL gBL := by
  unfold gramDet
  rw [Int.neg_mul_neg]

theorem gramDet_symm_diag (gBB gLL gBL : Int) : gramDet gBB gLL gBL = gramDet gLL gBB gBL := by
  unfold gramDet
  rw [Int.mul_comm gBB gLL]

theorem gramDet_mono_gBB {g1 g2 gLL gBL : Int} (hl : 0 <= gLL) (hg : g1 <= g2) :
    gramDet g1 gLL gBL <= gramDet g2 gLL gBL :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hg hl) (gBL * gBL)

theorem gramDet_mono_gLL {gBB l1 l2 gBL : Int} (hb : 0 <= gBB) (hl : l1 <= l2) :
    gramDet gBB l1 gBL <= gramDet gBB l2 gBL :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hl hb) (gBL * gBL)

theorem gramDet_scale (k gBB gLL gBL : Int) :
    gramDet (k * gBB) (k * gLL) (k * gBL) = k * k * gramDet gBB gLL gBL := by
  unfold gramDet
  have h1 : (k * gBB) * (k * gLL) = k * k * (gBB * gLL) := by
    rw [Int.mul_assoc k gBB (k * gLL), Int.mul_comm gBB (k * gLL), Int.mul_assoc k gLL gBB, Int.mul_comm gLL gBB]
    rw [<- Int.mul_assoc k k (gBB * gLL)]
  have h2 : (k * gBL) * (k * gBL) = k * k * (gBL * gBL) := by
    rw [Int.mul_assoc k gBL (k * gBL), Int.mul_comm gBL (k * gBL), Int.mul_assoc k gBL gBL]
    rw [<- Int.mul_assoc k k (gBL * gBL)]
  rw [h1, h2, <- Int.mul_sub (k * k) (gBB * gLL) (gBL * gBL)]

theorem psdAmGmGap_nonneg {sB gBB sL gLL : Int} (hsB : 0 <= sB) (hgB : 0 <= gBB) (hsL : 0 <= sL) (hgL : 0 <= gLL) :
    0 <= psdAmGmGap sB gBB sL gLL :=
  Int.add_nonneg (Int.mul_nonneg hsB hgB) (Int.mul_nonneg hsL hgL)

theorem am_gm_bilinear_sq (x y : Int) : 2 * (x * y) <= x * x + y * y := by
  apply Int.le_of_sub_nonneg
  have hid : x * x + y * y - 2 * (x * y) = (x - y) * (x - y) := by
    rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
    rw [@Int.sub_eq_add_neg (x * x) (x * y), @Int.sub_eq_add_neg (x * y) (y * y)]
    rw [@Int.sub_eq_add_neg (_ + -_) (_ + -_), @Int.neg_add _ (-(y * y)), Int.neg_neg]
    rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y)]
    rw [<- Int.add_assoc (-(x * y)) (-(x * y)) (y * y), Int.add_comm (-(x * y) + -(x * y)) (y * y)]
    rw [<- Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
    rw [<- @Int.neg_add (x * y) (x * y), <- Int.two_mul (x * y), <- @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]
  rw [hid]
  exact gw_sq_nonneg (x - y)

theorem psdAmGmGap_ge_two_cross {aB aL : Int} :
    2 * (aB * aL) <= psdAmGmGap aB aB aL aL := am_gm_bilinear_sq aB aL

theorem etaMargin_nonneg_of_le {eta denom num : Int} (h : num <= eta * denom) :
    0 <= etaMargin eta denom num := Int.sub_nonneg_of_le h

theorem etaMargin_mono_eta {e1 e2 denom num : Int} (hd : 0 <= denom) (he : e1 <= e2) :
    etaMargin e1 denom num <= etaMargin e2 denom num :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right he hd) num

theorem etaMargin_anti_num {eta denom n1 n2 : Int} (hn : n1 <= n2) :
    etaMargin eta denom n2 <= etaMargin eta denom n1 := by
  unfold etaMargin
  rw [@Int.sub_eq_add_neg (eta * denom) n2, @Int.sub_eq_add_neg (eta * denom) n1]
  exact Int.add_le_add_left (Int.neg_le_neg hn) (eta * denom)

theorem etaMargin_zero_cross {eta denom : Int} (he : 0 <= eta) (hd : 0 <= denom) :
    0 <= etaMargin eta denom 0 := by
  unfold etaMargin
  rw [Int.sub_zero]
  exact Int.mul_nonneg he hd

theorem imagDisp_nonneg {piA mu3 : Int} (hp : 0 <= piA) (hm : 0 <= mu3) : 0 <= imagDisp piA mu3 :=
  Int.mul_nonneg hp hm

theorem imagDisp_zero (mu3 : Int) : imagDisp 0 mu3 = 0 := Int.zero_mul mu3

theorem imagDisp_mono_mu {piA m1 m2 : Int} (hp : 0 <= piA) (hm : m1 <= m2) :
    imagDisp piA m1 <= imagDisp piA m2 := Int.mul_le_mul_of_nonneg_left hm hp

theorem psdAmGmGap_scale (k sB gBB sL gLL : Int) :
    psdAmGmGap (k * sB) gBB (k * sL) gLL = k * psdAmGmGap sB gBB sL gLL := by
  unfold psdAmGmGap
  rw [Int.mul_assoc k sB gBB, Int.mul_assoc k sL gLL, <- Int.mul_add k (sB * gBB) (sL * gLL)]

end PtaMassiveGwGramBound
