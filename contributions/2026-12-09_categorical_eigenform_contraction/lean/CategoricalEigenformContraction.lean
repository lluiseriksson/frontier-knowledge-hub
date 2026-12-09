/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11091
  Bogdan Banu — Eigenform Pullback Lyapunov Contraction & Defect Horizon Bounds
  (20 theorems, Init-only).
-/

namespace CategoricalEigenformContraction

def stepPot (v gam del : Int) : Int := v - gam + del

def effMargin (gam del : Int) : Int := gam - del

def horizonSlack (k gam del r : Int) : Int := k * effMargin gam del - (r - del)

theorem effMargin_zero_defect (gam : Int) : effMargin gam 0 = gam := by
  unfold effMargin
  exact Int.sub_zero gam

theorem effMargin_pos {gam del : Int} (h : del < gam) : 0 < effMargin gam del :=
  Int.sub_pos_of_lt h

theorem effMargin_nonneg {gam del : Int} (h : del <= gam) : 0 <= effMargin gam del :=
  Int.sub_nonneg_of_le h

theorem effMargin_mono_gam {g1 g2 del : Int} (hg : g1 <= g2) : effMargin g1 del <= effMargin g2 del :=
  Int.sub_le_sub_right hg del

theorem effMargin_anti_del {gam d1 d2 : Int} (hd : d1 <= d2) : effMargin gam d2 <= effMargin gam d1 :=
  Int.sub_le_sub_left hd gam

theorem stepPot_eq_sub_margin (v gam del : Int) : stepPot v gam del = v - effMargin gam del := by
  unfold stepPot effMargin
  rw [@Int.sub_eq_add_neg v gam, @Int.sub_eq_add_neg v (gam - del), @Int.sub_eq_add_neg gam del]
  rw [@Int.neg_add gam (-del), Int.neg_neg, Int.add_assoc v (-gam) del]

theorem stepPot_drop (v gam del : Int) : v - stepPot v gam del = effMargin gam del := by
  rw [stepPot_eq_sub_margin]
  rw [@Int.sub_eq_add_neg v (v - effMargin gam del), @Int.sub_eq_add_neg v (effMargin gam del)]
  rw [@Int.neg_add v (-(effMargin gam del)), Int.neg_neg, <- Int.add_assoc v (-v) (effMargin gam del)]
  rw [Int.add_right_neg, Int.zero_add]

theorem stepPot_lt {v gam del : Int} (h : del < gam) : stepPot v gam del < v := by
  rw [stepPot_eq_sub_margin]
  have hp := effMargin_pos h
  have h1 := Int.add_lt_add_right hp (v - effMargin gam del)
  rw [Int.zero_add, Int.add_comm (effMargin gam del) (v - effMargin gam del), Int.sub_add_cancel] at h1
  exact h1

theorem stepPot_le {v gam del : Int} (h : del <= gam) : stepPot v gam del <= v := by
  apply Int.le_of_sub_nonneg
  rw [stepPot_drop]
  exact effMargin_nonneg h

theorem stepPot_eq_self {v gam : Int} : stepPot v gam gam = v := by
  rw [stepPot_eq_sub_margin]
  unfold effMargin
  rw [Int.sub_self, Int.sub_zero]

theorem stepPot_two_step (v gam del : Int) :
    stepPot (stepPot v gam del) gam del = v - 2 * effMargin gam del := by
  rw [stepPot_eq_sub_margin, stepPot_eq_sub_margin]
  rw [Int.two_mul (effMargin gam del), @Int.sub_eq_add_neg (v - effMargin gam del) (effMargin gam del)]
  rw [@Int.sub_eq_add_neg v (effMargin gam del), Int.add_assoc v (-(effMargin gam del)) (-(effMargin gam del))]
  rw [<- @Int.neg_add (effMargin gam del) (effMargin gam del), <- @Int.sub_eq_add_neg v _]

theorem stepPot_ge_del {v gam del : Int} (hv : gam <= v) : del <= stepPot v gam del := by
  unfold stepPot
  have h0 := Int.sub_nonneg_of_le hv
  have h1 := Int.add_le_add_right h0 del
  rw [Int.zero_add] at h1
  exact h1

theorem stepPot_mono_v {v1 v2 gam del : Int} (hv : v1 <= v2) : stepPot v1 gam del <= stepPot v2 gam del :=
  Int.add_le_add_right (Int.sub_le_sub_right hv gam) del

theorem stepPot_mono_del {v gam d1 d2 : Int} (hd : d1 <= d2) : stepPot v gam d1 <= stepPot v gam d2 :=
  Int.add_le_add_left hd (v - gam)

theorem stepPot_anti_gam {v g1 g2 del : Int} (hg : g1 <= g2) : stepPot v g2 del <= stepPot v g1 del :=
  Int.add_le_add_right (Int.sub_le_sub_left hg v) del

theorem horizonSlack_nonneg_le {k gam del r : Int} (h : r - del <= k * effMargin gam del) :
    0 <= horizonSlack k gam del r :=
  Int.sub_nonneg_of_le h

theorem horizonSlack_zero_r {k gam del : Int} (h0 : 0 <= k) (hm : del <= gam) (hdel : 0 <= del) :
    0 <= horizonSlack k gam del 0 := by
  unfold horizonSlack
  rw [Int.zero_sub, @Int.sub_eq_add_neg (k * effMargin gam del) (-del), Int.neg_neg]
  exact Int.add_nonneg (Int.mul_nonneg h0 (effMargin_nonneg hm)) hdel

theorem horizonSlack_step_k (k gam del r : Int) :
    horizonSlack (k + 1) gam del r = horizonSlack k gam del r + effMargin gam del := by
  unfold horizonSlack
  rw [Int.add_mul k 1 (effMargin gam del), Int.one_mul]
  rw [@Int.sub_eq_add_neg (k * effMargin gam del + effMargin gam del) (r - del)]
  rw [@Int.sub_eq_add_neg (k * effMargin gam del) (r - del)]
  rw [Int.add_assoc (k * effMargin gam del) (effMargin gam del) (-(r - del))]
  rw [Int.add_comm (effMargin gam del) (-(r - del))]
  rw [<- Int.add_assoc (k * effMargin gam del) (-(r - del)) (effMargin gam del)]

theorem horizonSlack_mono_k {k1 k2 gam del r : Int} (hk : k1 <= k2) (hm : del <= gam) :
    horizonSlack k1 gam del r <= horizonSlack k2 gam del r := by
  unfold horizonSlack
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hk (effMargin_nonneg hm)) (r - del)

theorem stepPot_reach_below {v k gam del r : Int}
    (hs : r - del <= k * effMargin gam del) (hv : v <= r) :
    v - k * effMargin gam del <= del := by
  have h1 := Int.sub_le_sub hv hs
  rw [@Int.sub_eq_add_neg r (r - del), @Int.sub_eq_add_neg r del, @Int.neg_add r (-del), Int.neg_neg] at h1
  rw [<- Int.add_assoc r (-r) del, Int.add_right_neg, Int.zero_add] at h1
  exact h1

end CategoricalEigenformContraction
