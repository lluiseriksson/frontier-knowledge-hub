/-
  arXiv:2612.10714 — IMALCast: Critical Success Index Decomposition & Alignment Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CsiBinaryOverlapScore

def binXorSq (b bh : Int) : Int := (b - bh) * (b - bh)
def csiDen (tp fp fn : Int) : Int := tp + fp + fn

theorem bin_sym_diff_split (b bh : Int) (hb : b * b = b) (hbh : bh * bh = bh) :
    binXorSq b bh = (b - b * bh) + (bh - b * bh) := by
  unfold binXorSq
  have hs : b - bh = b + -bh := Int.sub_eq_add_neg
  have hbb : (-bh) * (-bh) = bh * bh := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hbb, Int.neg_mul bh b, Int.mul_neg b bh, hb, hbh, Int.mul_comm bh b]
  have hs1 : (b - b * bh) + (bh - b * bh) = (b + -(b * bh)) + (bh + -(b * bh)) := by
    have ha : b - b * bh = b + -(b * bh) := Int.sub_eq_add_neg
    have hbc : bh - b * bh = bh + -(b * bh) := Int.sub_eq_add_neg
    rw [ha, hbc]
  rw [hs1, Int.add_comm bh (-(b * bh))]

theorem binary_zero_idem : (0 : Int) * 0 = 0 := rfl

theorem binary_one_idem : (1 : Int) * 1 = 1 := rfl

theorem bin_xor_nonneg (b bh : Int) : 0 <= binXorSq b bh := by
  unfold binXorSq
  have hsq (d : Int) : 0 <= d * d := by
    rcases Int.le_total 0 d with hd | hd
    · exact Int.mul_nonneg hd hd
    · have hn : 0 <= -d := Int.neg_nonneg.mpr hd
      have heq : d * d = (-d) * (-d) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [heq]
      exact Int.mul_nonneg hn hn
  exact hsq (b - bh)

theorem bin_xor_exact_match (b : Int) : binXorSq b b = 0 := by
  unfold binXorSq
  rw [Int.sub_self b, Int.zero_mul]

theorem bin_xor_mismatch_zero_one : binXorSq 0 1 = 1 := rfl

theorem bin_xor_mismatch_one_zero : binXorSq 1 0 = 1 := rfl

theorem csi_tp_le_den {tp fp fn : Int} (hfp : 0 <= fp) (hfn : 0 <= fn) :
    tp <= csiDen tp fp fn := by
  unfold csiDen
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hfp hfn)

theorem csi_den_nonneg {tp fp fn : Int} (htp : 0 <= tp) (hfp : 0 <= fp) (hfn : 0 <= fn) :
    0 <= csiDen tp fp fn := by
  unfold csiDen
  exact Int.add_nonneg (Int.add_nonneg htp hfp) hfn

theorem csi_perfect_hit (tp : Int) : csiDen tp 0 0 = tp := by
  unfold csiDen
  rw [Int.add_zero, Int.add_zero]

theorem csi_miss_penalty_monotone {tp fp fn1 fn2 : Int} (hfn : fn1 <= fn2) :
    csiDen tp fp fn1 <= csiDen tp fp fn2 := by
  unfold csiDen
  exact Int.add_le_add_left hfn (tp + fp)

theorem csi_false_alarm_monotone {tp fp1 fp2 fn : Int} (hfp : fp1 <= fp2) :
    csiDen tp fp1 fn <= csiDen tp fp2 fn := by
  unfold csiDen
  exact Int.add_le_add_right (Int.add_le_add_left hfp tp) fn

theorem intensity_weight_ge_one {beta s : Int} (hb : 0 <= beta) (hs : 0 <= s) :
    1 <= 1 + beta * s :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hb hs)

theorem intensity_weight_monotone {beta s1 s2 : Int} (hb : 0 <= beta) (hs : s1 <= s2) :
    1 + beta * s1 <= 1 + beta * s2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hb) 1

theorem wmae_term_dominates_mae {w err : Int} (hw : 1 <= w) (he : 0 <= err) :
    err <= w * err := by
  have h1 := Int.mul_le_mul_of_nonneg_right hw he
  rw [Int.one_mul] at h1
  exact h1

theorem wmae_two_sum_dominates {w1 w2 e1 e2 : Int}
    (hw1 : 1 <= w1) (hw2 : 1 <= w2) (he1 : 0 <= e1) (he2 : 0 <= e2) :
    e1 + e2 <= w1 * e1 + w2 * e2 :=
  Int.add_le_add (wmae_term_dominates_mae hw1 he1) (wmae_term_dominates_mae hw2 he2)

theorem cosine_loss_nonneg {dot normProd : Int} (h : dot <= normProd) :
    0 <= normProd - dot := Int.sub_nonneg.mpr h

theorem cosine_eps_strict {normSq eps : Int} (hn : 0 <= normSq) (he : 0 < eps) :
    0 < normSq + eps := by
  have h1 := Int.add_lt_add_left he normSq
  rw [Int.add_zero] at h1
  exact Int.lt_of_le_of_lt hn h1

theorem total_loss_split_add {iLoss aLoss lam : Int} (hi : 0 <= iLoss) (ha : aLoss <= 0) (hl : 0 <= lam) :
    0 <= iLoss - lam * aLoss := by
  have hs : iLoss - lam * aLoss = iLoss + -(lam * aLoss) := Int.sub_eq_add_neg
  have hneg : 0 <= -aLoss := Int.neg_nonneg.mpr ha
  have hmul : 0 <= -(lam * aLoss) := by
    rw [← Int.mul_neg]
    exact Int.mul_nonneg hl hneg
  rw [hs]
  exact Int.add_nonneg hi hmul

theorem csi_tp_pos_den_pos {tp fp fn : Int} (htp : 0 < tp) (hfp : 0 <= fp) (hfn : 0 <= fn) :
    0 < csiDen tp fp fn :=
  Int.lt_of_lt_of_le htp (csi_tp_le_den hfp hfn)

end CsiBinaryOverlapScore
