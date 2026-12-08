/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11317
  Wang et al. — LQ-Molecule Multi-Term Loss & RMS Dynamic Gate
  (20 theorems, Init-only).
-/

namespace LqMoleculeStaticDynBalance

def lqLoss (we le wl ll wb lb la : Int) : Int :=
  we * le + wl * ll + wb * lb + la

def rmsGate (zs al rs zDyn : Int) : Int := zs + al * rs * zDyn

theorem lqLoss_nonneg {we le wl ll wb lb la : Int}
    (h1 : 0 <= we * le) (h2 : 0 <= wl * ll) (h3 : 0 <= wb * lb) (h4 : 0 <= la) :
    0 <= lqLoss we le wl ll wb lb la :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem lqLoss_ge_aux {we le wl ll wb lb la : Int}
    (h1 : 0 <= we * le) (h2 : 0 <= wl * ll) (h3 : 0 <= wb * lb) :
    la <= lqLoss we le wl ll wb lb la := by
  unfold lqLoss
  have hs := Int.add_le_add_right (Int.add_nonneg (Int.add_nonneg h1 h2) h3) la
  rw [Int.zero_add] at hs
  exact hs

theorem lqLoss_ge_edm {we le wl ll wb lb la : Int}
    (h2 : 0 <= wl * ll) (h3 : 0 <= wb * lb) (h4 : 0 <= la) :
    we * le <= lqLoss we le wl ll wb lb la := by
  unfold lqLoss
  have hr : 0 <= wl * ll + wb * lb + la := Int.add_nonneg (Int.add_nonneg h2 h3) h4
  have hs := Int.add_le_add_left hr (we * le)
  rw [Int.add_zero] at hs
  rw [Int.add_assoc (we * le) (wl * ll) (wb * lb)]
  rw [Int.add_assoc (we * le) (wl * ll + wb * lb) la]
  exact hs

theorem lqLoss_no_aux (we le wl ll wb lb : Int) :
    lqLoss we le wl ll wb lb 0 = we * le + wl * ll + wb * lb := Int.add_zero _

theorem lqLoss_mono_aux {we le wl ll wb lb a1 a2 : Int} (h : a1 <= a2) :
    lqLoss we le wl ll wb lb a1 <= lqLoss we le wl ll wb lb a2 :=
  Int.add_le_add_left h _

theorem lqLoss_mono_edm {we e1 e2 wl ll wb lb la : Int} (hw : 0 <= we) (he : e1 <= e2) :
    lqLoss we e1 wl ll wb lb la <= lqLoss we e2 wl ll wb lb la :=
  Int.add_le_add_right
    (Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left he hw) (wl * ll)) (wb * lb))
    la

theorem lqLoss_mono_bond {we le wl ll wb b1 b2 la : Int} (hw : 0 <= wb) (hb : b1 <= b2) :
    lqLoss we le wl ll wb b1 la <= lqLoss we le wl ll wb b2 la :=
  Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hb hw) (we * le + wl * ll))
    la

theorem rmsGate_zero_alpha (zs rs zDyn : Int) : rmsGate zs 0 rs zDyn = zs := by
  unfold rmsGate
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem rmsGate_zero_rs (zs al zDyn : Int) : rmsGate zs al 0 zDyn = zs := by
  unfold rmsGate
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem rmsGate_zero_dyn (zs al rs : Int) : rmsGate zs al rs 0 = zs := by
  unfold rmsGate
  rw [Int.mul_zero, Int.add_zero]

theorem rmsGate_ge_stat {zs al rs zDyn : Int}
    (ha : 0 <= al) (hr : 0 <= rs) (hz : 0 <= zDyn) :
    zs <= rmsGate zs al rs zDyn := by
  unfold rmsGate
  have h := Int.add_le_add_left (Int.mul_nonneg (Int.mul_nonneg ha hr) hz) zs
  rw [Int.add_zero] at h
  exact h

theorem rmsGate_mono_stat {z1 z2 al rs zDyn : Int} (hz : z1 <= z2) :
    rmsGate z1 al rs zDyn <= rmsGate z2 al rs zDyn :=
  Int.add_le_add_right hz _

theorem rmsGate_mono_dyn {zs al rs d1 d2 : Int}
    (ha : 0 <= al) (hr : 0 <= rs) (hd : d1 <= d2) :
    rmsGate zs al rs d1 <= rmsGate zs al rs d2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hd (Int.mul_nonneg ha hr)) zs

theorem rmsGate_add_dyn (zs al rs d1 d2 : Int) :
    rmsGate zs al rs (d1 + d2) = rmsGate zs al rs d1 + al * rs * d2 := by
  unfold rmsGate
  rw [Int.mul_add (al * rs) d1 d2, <- Int.add_assoc zs (al * rs * d1) (al * rs * d2)]

theorem rmsGate_neg_alpha (zs al rs zDyn : Int) :
    rmsGate zs (-al) rs (-zDyn) = rmsGate zs al rs zDyn := by
  unfold rmsGate
  rw [Int.neg_mul al rs, Int.neg_mul_neg (al * rs) zDyn]

theorem lqLoss_scale_weights (k we le wl ll wb lb : Int) :
    lqLoss (k * we) le (k * wl) ll (k * wb) lb 0 =
      k * lqLoss we le wl ll wb lb 0 := by
  unfold lqLoss
  rw [Int.add_zero, Int.add_zero]
  rw [Int.mul_assoc k we le, Int.mul_assoc k wl ll, Int.mul_assoc k wb lb]
  rw [<- Int.mul_add k (we * le) (wl * ll), <- Int.mul_add k (we * le + wl * ll) (wb * lb)]

theorem lqLoss_sample : lqLoss 1 2 1 3 2 4 5 = 18 := rfl

theorem rmsGate_sample_active : rmsGate 5 2 3 4 = 29 := rfl

theorem rmsGate_sample_static : rmsGate 5 0 3 4 = 5 := rfl

theorem lqLoss_zero_sample : lqLoss 0 7 0 8 0 9 4 = 4 := rfl

end LqMoleculeStaticDynBalance
