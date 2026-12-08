/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11517
  Xiao, Cao & Li — TriviumDB Execution Prefetch vs Adaptive Cost Bounds
  (20 theorems, Init-only).
-/

namespace TriviumdbScanBreakevenBounds

def clampVec (b sb : Int) : Int := if b <= sb then b else sb

def costPf (cIdx sN cPld cVec : Int) : Int := cIdx + sN * (cPld + cVec)

def costAf (cNav b sb cPld cVec : Int) : Int := cNav + b * cPld + clampVec b sb * cVec

theorem clampVec_le_b (b sb : Int) : clampVec b sb <= b := by
  unfold clampVec
  split
  · exact Int.le_refl b
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem clampVec_le_sb (b sb : Int) : clampVec b sb <= sb := by
  unfold clampVec
  split
  · next h => exact h
  · exact Int.le_refl sb

theorem clampVec_eq_sb {b sb : Int} (h : sb <= b) : clampVec b sb = sb := by
  unfold clampVec
  split
  · next hb => exact Int.le_antisymm hb h
  · rfl

theorem clampVec_eq_b {b sb : Int} (h : b <= sb) : clampVec b sb = b := by
  unfold clampVec
  split
  · rfl
  · next hn => exact absurd h hn

theorem clampVec_idem (b : Int) : clampVec b b = b :=
  clampVec_eq_b (Int.le_refl b)

theorem clampVec_nonneg {b sb : Int} (hb : 0 <= b) (hsb : 0 <= sb) : 0 <= clampVec b sb := by
  unfold clampVec
  split
  · exact hb
  · exact hsb

theorem clampVec_mono_sb {b s1 s2 : Int} (h : s1 <= s2) : clampVec b s1 <= clampVec b s2 := by
  unfold clampVec
  split
  · next h1 =>
    split
    · exact Int.le_refl b
    · next hn => exact absurd (Int.le_trans h1 h) hn
  · next hn1 =>
    split
    · exact Int.le_of_lt (Int.lt_of_not_ge hn1)
    · exact h

theorem costPf_zero_sN (cIdx cPld cVec : Int) : costPf cIdx 0 cPld cVec = cIdx := by
  unfold costPf
  rw [Int.zero_mul, Int.add_zero]

theorem costPf_nonneg {cIdx sN cPld cVec : Int}
    (h1 : 0 <= cIdx) (h2 : 0 <= sN) (h3 : 0 <= cPld) (h4 : 0 <= cVec) :
    0 <= costPf cIdx sN cPld cVec :=
  Int.add_nonneg h1 (Int.mul_nonneg h2 (Int.add_nonneg h3 h4))

theorem costPf_mono_sN {cIdx n1 n2 cPld cVec : Int}
    (hn : n1 <= n2) (hp : 0 <= cPld) (hv : 0 <= cVec) :
    costPf cIdx n1 cPld cVec <= costPf cIdx n2 cPld cVec :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hn (Int.add_nonneg hp hv)) cIdx

theorem costPf_mono_idx {i1 i2 sN cPld cVec : Int} (h : i1 <= i2) :
    costPf i1 sN cPld cVec <= costPf i2 sN cPld cVec :=
  Int.add_le_add_right h _

theorem costAf_zero_b (cNav cPld cVec : Int) (_hv : 0 <= cVec) :
    costAf cNav 0 0 cPld cVec = cNav := by
  unfold costAf clampVec
  rw [Int.zero_mul, Int.add_zero]
  split
  · rw [Int.zero_mul, Int.add_zero]
  · next hn => exact absurd (Int.le_refl (0 : Int)) hn

theorem costAf_nonneg {cNav b sb cPld cVec : Int}
    (h1 : 0 <= cNav) (h2 : 0 <= b) (h3 : 0 <= sb) (h4 : 0 <= cPld) (h5 : 0 <= cVec) :
    0 <= costAf cNav b sb cPld cVec :=
  Int.add_nonneg (Int.add_nonneg h1 (Int.mul_nonneg h2 h4)) (Int.mul_nonneg (clampVec_nonneg h2 h3) h5)

theorem costAf_mono_sb {cNav b s1 s2 cPld cVec : Int}
    (hs : s1 <= s2) (hv : 0 <= cVec) :
    costAf cNav b s1 cPld cVec <= costAf cNav b s2 cPld cVec :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right (clampVec_mono_sb hs) hv) _

theorem costAf_mono_nav {n1 n2 b sb cPld cVec : Int} (h : n1 <= n2) :
    costAf n1 b sb cPld cVec <= costAf n2 b sb cPld cVec :=
  Int.add_le_add_right (Int.add_le_add_right h _) _

theorem costAf_le_full_vec {cNav b sb cPld cVec : Int} (hv : 0 <= cVec) :
    costAf cNav b sb cPld cVec <= cNav + b * cPld + b * cVec :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right (clampVec_le_b b sb) hv) _

theorem costAf_at_full (cNav b cPld cVec : Int) :
    costAf cNav b b cPld cVec = cNav + b * cPld + b * cVec := by
  unfold costAf
  rw [clampVec_idem]

theorem clampVec_sample : clampVec 100 30 = 30 := rfl

theorem costPf_sample : costPf 10 5 2 3 = 35 := rfl

theorem costAf_sample : costAf 50 100 20 1 4 = 230 := rfl

end TriviumdbScanBreakevenBounds
