/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11364
  Lukassen & Weisser — Callboard Rational Decay Denominator & Log-Odds Predictor
  (20 theorems, Init-only).
-/

namespace CallboardVenueDecayWeights

def decayDen (r a : Int) : Int := (15 + r) * (20 + 3 * a)

def logitLin (l0 gf zf gq ms zq : Int) : Int := l0 + gf * zf + gq * ms * zq

theorem decayDen_zero : decayDen 0 0 = 300 := rfl

theorem decayDen_ge_base {r a : Int} (hr : 0 <= r) (ha : 0 <= a) :
    300 <= decayDen r a := by
  unfold decayDen
  have h1 : 15 <= 15 + r := Int.le_add_of_nonneg_right hr
  have h2 : 20 <= 20 + 3 * a :=
    Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 3)) ha)
  have hm := Int.mul_le_mul h1 h2 (by decide : (0 : Int) <= 20) (Int.le_trans (by decide : (0 : Int) <= 15) h1)
  exact hm

theorem decayDen_pos {r a : Int} (hr : 0 <= r) (ha : 0 <= a) : 0 < decayDen r a :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 300) (decayDen_ge_base hr ha)

theorem decayDen_mono_r {r1 r2 a : Int} (hr : r1 <= r2) (ha : 0 <= a) :
    decayDen r1 a <= decayDen r2 a := by
  unfold decayDen
  have h2 : 0 <= 20 + 3 * a :=
    Int.le_trans (by decide : (0 : Int) <= 20)
      (Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 3)) ha))
  exact Int.mul_le_mul_of_nonneg_right (Int.add_le_add_left hr 15) h2

theorem decayDen_mono_a {r a1 a2 : Int} (hr : 0 <= r) (ha : a1 <= a2) :
    decayDen r a1 <= decayDen r a2 := by
  unfold decayDen
  have h1 : 0 <= 15 + r := Int.le_trans (by decide : (0 : Int) <= 15) (Int.le_add_of_nonneg_right hr)
  have ha3 : 3 * a1 <= 3 * a2 :=
    Int.mul_le_mul_of_nonneg_left ha (Int.le_of_lt (by decide : (0 : Int) < 3))
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left ha3 20) h1

theorem decayDen_mono {r1 r2 a1 a2 : Int}
    (hr0 : 0 <= r1) (hr : r1 <= r2) (ha0 : 0 <= a1) (ha : a1 <= a2) :
    decayDen r1 a1 <= decayDen r2 a2 :=
  Int.le_trans (decayDen_mono_r hr ha0) (decayDen_mono_a (Int.le_trans hr0 hr) ha)

theorem decayDen_add_r (r a dr : Int) :
    decayDen (r + dr) a = decayDen r a + dr * (20 + 3 * a) := by
  unfold decayDen
  rw [<- Int.add_assoc 15 r dr, Int.add_mul (15 + r) dr (20 + 3 * a)]

theorem decayDen_r15_a0 : decayDen 15 0 = 600 := rfl

theorem logitLin_no_stage (l0 gf zf gq zq : Int) :
    logitLin l0 gf zf gq 0 zq = l0 + gf * zf := by
  unfold logitLin
  rw [Int.mul_zero gq, Int.zero_mul zq, Int.add_zero]

theorem logitLin_zero_feats (l0 gf gq ms : Int) :
    logitLin l0 gf 0 gq ms 0 = l0 := by
  unfold logitLin
  rw [Int.mul_zero gf, Int.mul_zero (gq * ms), Int.add_zero, Int.add_zero]

theorem logitLin_mono_l0 {a b gf zf gq ms zq : Int} (h : a <= b) :
    logitLin a gf zf gq ms zq <= logitLin b gf zf gq ms zq := by
  unfold logitLin
  exact Int.add_le_add_right (Int.add_le_add_right h (gf * zf)) (gq * ms * zq)

theorem logitLin_mono_zf {l0 gf z1 z2 gq ms zq : Int} (hg : 0 <= gf) (hz : z1 <= z2) :
    logitLin l0 gf z1 gq ms zq <= logitLin l0 gf z2 gq ms zq := by
  unfold logitLin
  exact Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hz hg) l0)
    (gq * ms * zq)

theorem logitLin_mono_zq {l0 gf zf gq ms z1 z2 : Int} (hg : 0 <= gq) (hm : 0 <= ms) (hz : z1 <= z2) :
    logitLin l0 gf zf gq ms z1 <= logitLin l0 gf zf gq ms z2 := by
  unfold logitLin
  exact Int.add_le_add_left
    (Int.mul_le_mul_of_nonneg_left hz (Int.mul_nonneg hg hm))
    (l0 + gf * zf)

theorem logitLin_shift_l0 (l0 c gf zf gq ms zq : Int) :
    logitLin (l0 + c) gf zf gq ms zq = logitLin l0 gf zf gq ms zq + c := by
  unfold logitLin
  rw [Int.add_assoc l0 c (gf * zf), Int.add_comm c (gf * zf), <- Int.add_assoc l0 (gf * zf) c]
  rw [Int.add_assoc (l0 + gf * zf) c (gq * ms * zq), Int.add_comm c (gq * ms * zq)]
  rw [<- Int.add_assoc (l0 + gf * zf) (gq * ms * zq) c]

theorem logitLin_add_zf (l0 gf z1 z2 gq ms zq : Int) :
    logitLin l0 gf (z1 + z2) gq ms zq = logitLin l0 gf z1 gq ms zq + gf * z2 := by
  unfold logitLin
  rw [Int.mul_add gf z1 z2, <- Int.add_assoc l0 (gf * z1) (gf * z2)]
  rw [Int.add_assoc (l0 + gf * z1) (gf * z2) (gq * ms * zq), Int.add_comm (gf * z2) (gq * ms * zq)]
  rw [<- Int.add_assoc (l0 + gf * z1) (gq * ms * zq) (gf * z2)]

theorem logitLin_unit_stage (l0 gf zf gq zq : Int) :
    logitLin l0 gf zf gq 1 zq = l0 + gf * zf + gq * zq := by
  unfold logitLin
  rw [Int.mul_one]

theorem decayDen_ge_r {r a : Int} (hr : 0 <= r) (ha : 0 <= a) : (15 + r) * 20 <= decayDen r a := by
  unfold decayDen
  exact Int.mul_le_mul_of_nonneg_left
    (Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 3)) ha))
    (Int.le_trans (by decide : (0 : Int) <= 15) (Int.le_add_of_nonneg_right hr))

theorem decayDen_sample : decayDen 30 10 = 2250 := rfl

theorem logitLin_sample : logitLin 0 2 3 1 1 5 = 11 := rfl

theorem logitLin_sample_nostage : logitLin 1 2 3 9 0 5 = 7 := rfl

end CallboardVenueDecayWeights
