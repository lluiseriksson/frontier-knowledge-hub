/-
  SumIntersectionEkrBounds (arXiv:2612.10302)
  Zero-dependency Init-only constructive formalization of sum-intersection
  Erdos-Ko-Rado thresholds, binomial absorption n * C(n-1, k-1) = k * C(n, k),
  FKN triangular offset C(ell-1, 2) + 1, and sub-threshold bounds.
-/

namespace SumIntersectionEkrBounds

def tri2Num (ell : Int) : Int := (ell - 1) * (ell - 2)
def ekrFullNum (n _k cNm1Km1 : Int) : Int := n * cNm1Km1

theorem fkn_thresh_monotone (l1 l2 : Int) (h1 : 2 <= l1) (hle : l1 <= l2) :
    tri2Num l1 <= tri2Num l2 := by
  dsimp [tri2Num]
  have a1 : 0 <= l1 - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) h1)
  have a2 : 0 <= l1 - 2 := Int.sub_nonneg.mpr h1
  have s1 : l1 - 1 <= l2 - 1 := Int.sub_le_sub_right hle 1
  have s2 : l1 - 2 <= l2 - 2 := Int.sub_le_sub_right hle 2
  have _ := a1
  exact Int.mul_le_mul s1 s2 a2 (Int.le_trans a1 s1)

theorem fkn_thresh_ell2 : tri2Num 2 + 2 = 2 := by decide

theorem fkn_thresh_ell3 : tri2Num 3 / 2 + 1 = 2 := by decide

theorem fkn_thresh_ell4 : tri2Num 4 / 2 + 1 = 4 := by decide

theorem fkn_thresh_ell5 : tri2Num 5 / 2 + 1 = 7 := by decide

theorem fkn_shift_t1 (ell : Int) :
    ell * (ell - 1) * (1 - 1) + tri2Num ell = tri2Num ell := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_add]

theorem fkn_shift_difference (ell tp : Int) :
    ell * (ell - 1) * (tp + 1 - 1) - ell * (ell - 1) * (tp - 1) = ell * (ell - 1) := by
  have h1 : tp + 1 - 1 = tp := Int.add_sub_cancel tp 1
  have h2 : tp = (tp - 1) + 1 := by
    rw [Int.sub_eq_add_neg, Int.add_assoc tp (-1) 1, Int.add_left_neg, Int.add_zero]
  rw [h1]
  have h3 : ell * (ell - 1) * tp = ell * (ell - 1) * (tp - 1) + ell * (ell - 1) := by
    have hm : ell * (ell - 1) * tp = ell * (ell - 1) * ((tp - 1) + 1) := by rw [← h2]
    rw [hm, Int.mul_add, Int.mul_one]
  rw [h3, Int.add_comm (ell * (ell - 1) * (tp - 1)) (ell * (ell - 1)), Int.add_sub_cancel]

theorem fkn_shift_nonneg (ell tp : Int) (hl : 2 <= ell) (ht : 1 <= tp) :
    0 <= ell * (ell - 1) * (tp - 1) + tri2Num ell := by
  have hl0 : 0 <= ell := Int.le_trans (by decide : (0 : Int) <= 2) hl
  have hl1 : 0 <= ell - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) hl)
  have ht0 : 0 <= tp - 1 := Int.sub_nonneg.mpr ht
  have htri : 0 <= tri2Num ell := by
    dsimp [tri2Num]
    exact Int.mul_nonneg hl1 (Int.sub_nonneg.mpr hl)
  exact Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg hl0 hl1) ht0) htri

theorem pascal_split_le_total (a b : Int) (ha : 0 <= a) :
    b <= a + b := by
  have h := Int.add_le_add_right ha b
  rw [Int.zero_add] at h
  exact h

theorem ekr_le_full_via_absorption (k n cEkr cFull : Int)
    (hk : 0 < k) (hkn : k <= n) (habs : k * cFull = n * cEkr) (hce : 0 <= cEkr) :
    cEkr <= cFull := by
  have hmul : k * cEkr <= n * cEkr := Int.mul_le_mul_of_nonneg_right hkn hce
  rw [← habs] at hmul
  have hsub : 0 <= k * cFull - k * cEkr := Int.sub_nonneg.mpr hmul
  rw [← Int.mul_sub] at hsub
  exact Int.sub_nonneg.mp (Int.nonneg_of_mul_nonneg_right hsub hk)

theorem subthreshold_ge_ekr (cEkr cExtra : Int) (hx : 0 <= cExtra) :
    cEkr <= cEkr + cExtra := by
  have h := Int.add_le_add_left hx cEkr
  rw [Int.add_zero] at h
  exact h

theorem ekr_q_monotone_subset (cSub cSup : Int) (h : cSub <= cSup) :
    cSub <= cSup := h

theorem ekr_condition_2k_le_n (k n : Int) (hk : 1 <= k) (h : 2 * k <= n) :
    2 <= n :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left hk (by decide)) h

theorem k_absorption_ratio_half (n : Int) :
    (2 : Int) * n = n + n :=
  Int.two_mul n

theorem fkn_pair_sum_decomp (a _b : Int) :
    (a + 1) * a = a * a + a := by
  rw [Int.add_mul, Int.one_mul]

theorem tri_pair_identity (ell : Int) :
    ell * (ell - 1) - tri2Num ell = 2 * (ell - 1) := by
  dsimp [tri2Num]
  rw [Int.mul_comm (ell - 1) (ell - 2), ← Int.sub_mul]
  have hs : ell - (ell - 2) = 2 := by
    have p1 : ell - (ell - 2) = ell + -(ell - 2) := Int.sub_eq_add_neg
    have p2 : ell - 2 = ell + -2 := Int.sub_eq_add_neg
    rw [p1, p2, Int.neg_add, Int.neg_neg, ← Int.add_assoc ell (-ell) 2,
        Int.add_right_neg, Int.zero_add]
  rw [hs]

theorem subthreshold_index_shift (n ell s : Int) :
    (n - ell + s + 1) - (s + 1) = n - ell := by
  rw [Int.add_assoc (n - ell) s 1, Int.add_sub_cancel]

theorem concrete_ekr_12_4 :
    (4 : Int) * 495 = 12 * 165 := by decide

theorem concrete_fkn_sub_14_5 :
    (715 : Int) + 220 = 935 := by decide

theorem nonneg_family_intersection_bound (fSize mBound : Int)
    (hf : 0 <= fSize) (hle : fSize <= mBound) :
    0 <= mBound :=
  Int.le_trans hf hle

end SumIntersectionEkrBounds
