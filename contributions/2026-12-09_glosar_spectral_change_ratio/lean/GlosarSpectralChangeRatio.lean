/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11056
  Zhang et al. — GloSAR Normalized Relative Spectral Change S_rel Bounds
  (20 theorems, Init-only).
-/

namespace GlosarSpectralChangeRatio

def sarNum (a b : Int) : Int := b - a

def sarDen (a b eps : Int) : Int := a + b + eps

def sarSlack (a b eps : Int) : Int := sarDen a b eps - sarNum a b

theorem sarNum_zero (a : Int) : sarNum a a = 0 := by
  unfold sarNum
  exact Int.sub_self a

theorem sarNum_nonneg {a b : Int} (hle : a <= b) : 0 <= sarNum a b :=
  Int.sub_nonneg_of_le hle

theorem sarNum_pos {a b : Int} (hlt : a < b) : 0 < sarNum a b :=
  Int.sub_pos_of_lt hlt

theorem sarDen_pos {a b eps : Int} (ha : 0 <= a) (hb : 0 <= b) (he : 0 < eps) :
    0 < sarDen a b eps :=
  Int.add_pos_of_nonneg_of_pos (Int.add_nonneg ha hb) he

theorem sarDen_symm (a b eps : Int) : sarDen b a eps = sarDen a b eps := by
  unfold sarDen
  rw [Int.add_comm b a]

theorem sarSlack_eq (a b eps : Int) : sarSlack a b eps = 2 * a + eps := by
  unfold sarSlack sarDen sarNum
  rw [@Int.sub_eq_add_neg (a + b + eps) (b - a), @Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg]
  rw [Int.add_assoc (a + b) eps (-b + a), Int.add_comm eps (-b + a), Int.add_assoc (-b) a eps]
  rw [<- Int.add_assoc (a + b) (-b) (a + eps), Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]
  rw [<- Int.add_assoc a a eps, <- Int.two_mul a]

theorem sarSlack_ge_eps {a b eps : Int} (ha : 0 <= a) : eps <= sarSlack a b eps := by
  rw [sarSlack_eq]
  have h1 := Int.add_le_add_right (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha) eps
  rw [Int.zero_add] at h1
  exact h1

theorem sarSlack_pos {a b eps : Int} (ha : 0 <= a) (he : 0 < eps) : 0 < sarSlack a b eps :=
  Int.lt_of_lt_of_le he (sarSlack_ge_eps ha)

theorem sarNum_lt_sarDen {a b eps : Int} (ha : 0 <= a) (he : 0 < eps) :
    sarNum a b < sarDen a b eps := by
  have hp := @sarSlack_pos a b eps ha he
  unfold sarSlack at hp
  have h1 := Int.add_lt_add_right hp (sarNum a b)
  rw [Int.zero_add, Int.sub_add_cancel] at h1
  exact h1

theorem sarNum_le_sarDen {a b eps : Int} (ha : 0 <= a) (he : 0 <= eps) :
    sarNum a b <= sarDen a b eps := by
  apply Int.le_of_sub_nonneg
  change 0 <= sarSlack a b eps
  rw [sarSlack_eq]
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ha) he

theorem sarSlack_zero_a (b eps : Int) : sarSlack 0 b eps = eps := by
  rw [sarSlack_eq, Int.mul_zero, Int.zero_add]

theorem sarSlack_diag (a eps : Int) : sarSlack a a eps = sarDen a a eps := by
  unfold sarSlack
  rw [sarNum_zero, Int.sub_zero]

theorem sarNum_zero_a (b : Int) : sarNum 0 b = b := by
  unfold sarNum
  exact Int.sub_zero b

theorem sarDen_zero_a (b eps : Int) : sarDen 0 b eps = b + eps := by
  unfold sarDen
  rw [Int.zero_add]

theorem sarNum_mono_b {a b1 b2 : Int} (hb : b1 <= b2) : sarNum a b1 <= sarNum a b2 :=
  Int.sub_le_sub_right hb a

theorem sarDen_mono_eps {a b e1 e2 : Int} (he : e1 <= e2) : sarDen a b e1 <= sarDen a b e2 :=
  Int.add_le_add_left he (a + b)

theorem sarSlack_mono_a {a1 a2 b eps : Int} (ha : a1 <= a2) :
    sarSlack a1 b eps <= sarSlack a2 b eps := by
  rw [sarSlack_eq, sarSlack_eq]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left ha (by decide : (0 : Int) <= 2)) eps

theorem sarNum_shift (a b d : Int) : sarNum (a + d) (b + d) = sarNum a b := by
  unfold sarNum
  rw [@Int.sub_eq_add_neg (b + d) (a + d), @Int.neg_add a d]
  rw [Int.add_assoc b d (-a + -d), Int.add_comm (-a) (-d), <- Int.add_assoc d (-d) (-a)]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg b a]

theorem sarNum_add_chain (a b c : Int) : sarNum a b + sarNum b c = sarNum a c := by
  unfold sarNum
  rw [@Int.sub_eq_add_neg b a, @Int.sub_eq_add_neg c b, Int.add_comm b (-a)]
  rw [Int.add_assoc (-a) b (c + -b), Int.add_comm c (-b), <- Int.add_assoc b (-b) c]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-a) c, <- @Int.sub_eq_add_neg c a]

theorem sarDen_scale (k a b eps : Int) :
    sarDen (k * a) (k * b) (k * eps) = k * sarDen a b eps := by
  unfold sarDen
  rw [<- Int.mul_add k a b, <- Int.mul_add k (a + b) eps]

end GlosarSpectralChangeRatio
