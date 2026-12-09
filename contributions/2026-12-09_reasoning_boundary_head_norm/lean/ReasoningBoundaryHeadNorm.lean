/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10965
  Huang et al. — Reasoning-Boundary Attention Head Normalization & Suppression Conservation
  (20 theorems, Init-only).
-/

namespace ReasoningBoundaryHeadNorm

def headTotal (s1 s2 s3 : Int) : Int := s1 + s2 + s3

def attnKept (wTotal wBound : Int) : Int := wTotal - wBound

theorem headTotal_nonneg {s1 s2 s3 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= headTotal s1 s2 s3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem headTotal_ge_first {s1 s2 s3 : Int} (h2 : 0 <= s2) (h3 : 0 <= s3) :
    s1 <= headTotal s1 s2 s3 := by
  unfold headTotal
  have ha := Int.add_le_add_left (Int.add_nonneg h2 h3) s1
  rw [Int.add_zero, <- Int.add_assoc s1 s2 s3] at ha
  exact ha

theorem headTotal_ge_second {s1 s2 s3 : Int} (h1 : 0 <= s1) (h3 : 0 <= s3) :
    s2 <= headTotal s1 s2 s3 := by
  unfold headTotal
  have ha := Int.add_le_add_right h1 s2
  rw [Int.zero_add] at ha
  have hb := Int.add_le_add_left h3 (s1 + s2)
  rw [Int.add_zero] at hb
  exact Int.le_trans ha hb

theorem headTotal_ge_third {s1 s2 s3 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) :
    s3 <= headTotal s1 s2 s3 := by
  unfold headTotal
  have ha := Int.add_le_add_right (Int.add_nonneg h1 h2) s3
  rw [Int.zero_add] at ha
  exact ha

theorem headTotal_perm12 (s1 s2 s3 : Int) : headTotal s2 s1 s3 = headTotal s1 s2 s3 := by
  unfold headTotal
  rw [Int.add_comm s2 s1]

theorem headTotal_perm23 (s1 s2 s3 : Int) : headTotal s1 s3 s2 = headTotal s1 s2 s3 := by
  unfold headTotal
  rw [Int.add_assoc s1 s3 s2, Int.add_comm s3 s2, <- Int.add_assoc s1 s2 s3]

theorem headTotal_scale (k s1 s2 s3 : Int) :
    headTotal (k * s1) (k * s2) (k * s3) = k * headTotal s1 s2 s3 := by
  unfold headTotal
  rw [<- Int.mul_add k s1 s2, <- Int.mul_add k (s1 + s2) s3]

theorem headTotal_mono {a1 a2 b1 b2 c1 c2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) (hc : c1 <= c2) :
    headTotal a1 b1 c1 <= headTotal a2 b2 c2 := by
  unfold headTotal
  exact Int.add_le_add (Int.add_le_add ha hb) hc

theorem headTotal_pos_first {s1 s2 s3 : Int} (h1 : 0 < s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 < headTotal s1 s2 s3 :=
  Int.lt_of_lt_of_le h1 (headTotal_ge_first h2 h3)

theorem headTotal_uniform (s : Int) : headTotal s s s = 3 * s := by
  unfold headTotal
  have h3 : (3 : Int) = 1 + 2 := rfl
  rw [h3, Int.add_mul 1 2 s, Int.one_mul s, Int.two_mul s, <- Int.add_assoc s s s]

theorem attnKept_add_bound (wTotal wBound : Int) :
    attnKept wTotal wBound + wBound = wTotal :=
  Int.sub_add_cancel wTotal wBound

theorem attnKept_nonneg {wTotal wBound : Int} (hle : wBound <= wTotal) :
    0 <= attnKept wTotal wBound :=
  Int.sub_nonneg_of_le hle

theorem attnKept_pos {wTotal wBound : Int} (hlt : wBound < wTotal) :
    0 < attnKept wTotal wBound :=
  Int.sub_pos.mpr hlt

theorem attnKept_le_total {wTotal wBound : Int} (hb : 0 <= wBound) :
    attnKept wTotal wBound <= wTotal :=
  Int.sub_le_self wTotal hb

theorem attnKept_zero_bound (wTotal : Int) : attnKept wTotal 0 = wTotal :=
  Int.sub_zero wTotal

theorem attnKept_full_bound (wTotal : Int) : attnKept wTotal wTotal = 0 :=
  Int.sub_self wTotal

theorem attnKept_anti_bound {wTotal b1 b2 : Int} (hb : b1 <= b2) :
    attnKept wTotal b2 <= attnKept wTotal b1 :=
  Int.sub_le_sub_left hb wTotal

theorem attnKept_mono_total {t1 t2 wBound : Int} (ht : t1 <= t2) :
    attnKept t1 wBound <= attnKept t2 wBound :=
  Int.sub_le_sub_right ht wBound

theorem attnKept_scale (k wTotal wBound : Int) :
    attnKept (k * wTotal) (k * wBound) = k * attnKept wTotal wBound :=
  (Int.mul_sub k wTotal wBound).symm

theorem attnKept_renorm_ge {wTotal wBound wNonB : Int} (h : wNonB <= attnKept wTotal wBound) :
    wNonB + wBound <= wTotal := by
  have ha := Int.add_le_add_right h wBound
  rw [attnKept_add_bound] at ha
  exact ha

end ReasoningBoundaryHeadNorm
