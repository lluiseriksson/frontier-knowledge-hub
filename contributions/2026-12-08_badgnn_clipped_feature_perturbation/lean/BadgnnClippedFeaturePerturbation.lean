/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11681
  Khan & Bi — BadGNN Clipped Graph Feature Perturbation & Bilevel Weights
  (20 theorems, Init-only).
-/

namespace BadgnnClippedFeaturePerturbation

def clipFeats (x lo hi : Int) : Int :=
  if x <= lo then lo else if hi <= x then hi else x

def trigFeat (x sig fg lo hi : Int) : Int :=
  clipFeats (x + sig * fg) lo hi

def bilevelMix (a s lc lp : Int) : Int :=
  a * lc + (s - a) * lp

theorem clipFeats_ge_lo {x lo hi : Int} (h : lo <= hi) : lo <= clipFeats x lo hi := by
  unfold clipFeats
  split
  · exact Int.le_refl lo
  · next hn =>
    split
    · exact h
    · exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clipFeats_le_hi {x lo hi : Int} (h : lo <= hi) : clipFeats x lo hi <= hi := by
  unfold clipFeats
  split
  · exact h
  · next _ =>
    split
    · exact Int.le_refl hi
    · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem clipFeats_fixed {x lo hi : Int} (h1 : lo <= x) (h2 : x <= hi) :
    clipFeats x lo hi = x := by
  unfold clipFeats
  split
  · next hx => exact Int.le_antisymm h1 hx
  · next _ =>
    split
    · next hx2 => exact Int.le_antisymm hx2 h2
    · rfl

theorem clipFeats_idem {x lo hi : Int} (h : lo <= hi) :
    clipFeats (clipFeats x lo hi) lo hi = clipFeats x lo hi :=
  clipFeats_fixed (clipFeats_ge_lo h) (clipFeats_le_hi h)

theorem trigFeat_zero_sig {x fg lo hi : Int} (h1 : lo <= x) (h2 : x <= hi) :
    trigFeat x 0 fg lo hi = x := by
  unfold trigFeat
  rw [Int.zero_mul, Int.add_zero]
  exact clipFeats_fixed h1 h2

theorem trigFeat_zero_mask {x sig lo hi : Int} (h1 : lo <= x) (h2 : x <= hi) :
    trigFeat x sig 0 lo hi = x := by
  unfold trigFeat
  rw [Int.mul_zero, Int.add_zero]
  exact clipFeats_fixed h1 h2

theorem trigFeat_ge_lo {x sig fg lo hi : Int} (h : lo <= hi) :
    lo <= trigFeat x sig fg lo hi :=
  clipFeats_ge_lo h

theorem trigFeat_le_hi {x sig fg lo hi : Int} (h : lo <= hi) :
    trigFeat x sig fg lo hi <= hi :=
  clipFeats_le_hi h

theorem bilevelMix_pure_poison (s lc lp : Int) : bilevelMix 0 s lc lp = s * lp := by
  unfold bilevelMix
  rw [Int.zero_mul, Int.sub_zero, Int.zero_add]

theorem bilevelMix_pure_clean (s lc lp : Int) : bilevelMix s s lc lp = s * lc := by
  unfold bilevelMix
  rw [Int.sub_self s, Int.zero_mul, Int.add_zero]

theorem bilevelMix_diag (a s l : Int) : bilevelMix a s l l = s * l := by
  unfold bilevelMix
  rw [<- Int.add_mul a (s - a) l, Int.add_comm a (s - a), Int.sub_add_cancel s a]

theorem bilevelMix_lower {a s lc lp m : Int}
    (ha : 0 <= a) (hs : a <= s) (h1 : m <= lc) (h2 : m <= lp) :
    s * m <= bilevelMix a s lc lp := by
  rw [<- bilevelMix_diag a s m]
  unfold bilevelMix
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_left h1 ha)
    (Int.mul_le_mul_of_nonneg_left h2 (Int.sub_nonneg_of_le hs))

theorem bilevelMix_upper {a s lc lp u : Int}
    (ha : 0 <= a) (hs : a <= s) (h1 : lc <= u) (h2 : lp <= u) :
    bilevelMix a s lc lp <= s * u := by
  rw [<- bilevelMix_diag a s u]
  unfold bilevelMix
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_left h1 ha)
    (Int.mul_le_mul_of_nonneg_left h2 (Int.sub_nonneg_of_le hs))

theorem bilevelMix_nonneg {a s lc lp : Int}
    (ha : 0 <= a) (hs : a <= s) (hc : 0 <= lc) (hp : 0 <= lp) :
    0 <= bilevelMix a s lc lp :=
  Int.add_nonneg (Int.mul_nonneg ha hc) (Int.mul_nonneg (Int.sub_nonneg_of_le hs) hp)

theorem bilevelMix_mono_lc {a s l1 l2 lp : Int} (ha : 0 <= a) (h : l1 <= l2) :
    bilevelMix a s l1 lp <= bilevelMix a s l2 lp :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h ha) _

theorem bilevelMix_mono_lp {a s lc p1 p2 : Int} (hs : a <= s) (h : p1 <= p2) :
    bilevelMix a s lc p1 <= bilevelMix a s lc p2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.sub_nonneg_of_le hs)) _

theorem clipFeats_sample_mid : clipFeats 3 (-5) 5 = 3 := rfl

theorem trigFeat_sample_clamp : trigFeat 4 2 3 (-5) 5 = 5 := rfl

theorem bilevelMix_sample : bilevelMix 3 10 2 5 = 41 := rfl

theorem bilevelMix_half : bilevelMix 5 10 2 6 = 40 := rfl

end BadgnnClippedFeaturePerturbation
