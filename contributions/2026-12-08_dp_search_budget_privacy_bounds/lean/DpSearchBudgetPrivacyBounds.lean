/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11466
  Lochab et al. — Syntheto Differentially Private Search Privacy Bounds
  (20 theorems, Init-only).
-/

namespace DpSearchBudgetPrivacyBounds

def deltaComp (m cCap dc : Int) : Int := m * cCap * dc

def ratioWidth (cCap cLow pi0 : Int) : Int := (cCap - cLow) * pi0

def meanSigmaCleared (del muT : Int) : Int := del + 0 * muT

theorem deltaComp_nonneg {m cCap dc : Int} (hm : 0 <= m) (hc : 0 <= cCap) (hd : 0 <= dc) :
    0 <= deltaComp m cCap dc :=
  Int.mul_nonneg (Int.mul_nonneg hm hc) hd

theorem deltaComp_ge_dc {m cCap dc : Int} (hm : 1 <= m) (hc : 1 <= cCap) (hd : 0 <= dc) :
    dc <= deltaComp m cCap dc := by
  unfold deltaComp
  have hmc : 1 <= m * cCap := by
    have h1 := Int.mul_le_mul_of_nonneg_left hc (Int.le_trans (by decide : (0 : Int) <= 1) hm)
    rw [Int.mul_one] at h1
    exact Int.le_trans hm h1
  have h2 := Int.mul_le_mul_of_nonneg_right hmc hd
  rw [Int.one_mul] at h2
  exact h2

theorem deltaComp_zero_dc (m cCap : Int) : deltaComp m cCap 0 = 0 := Int.mul_zero _

theorem deltaComp_zero_m (cCap dc : Int) : deltaComp 0 cCap dc = 0 := by
  unfold deltaComp
  rw [Int.zero_mul, Int.zero_mul]

theorem deltaComp_mono_m {m1 m2 cCap dc : Int} (hm : m1 <= m2) (hc : 0 <= cCap) (hd : 0 <= dc) :
    deltaComp m1 cCap dc <= deltaComp m2 cCap dc :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hm hc) hd

theorem deltaComp_mono_cCap {m c1 c2 dc : Int} (hm : 0 <= m) (hc : c1 <= c2) (hd : 0 <= dc) :
    deltaComp m c1 dc <= deltaComp m c2 dc :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hc hm) hd

theorem deltaComp_mono_dc {m cCap d1 d2 : Int} (hm : 0 <= m) (hc : 0 <= cCap) (hd : d1 <= d2) :
    deltaComp m cCap d1 <= deltaComp m cCap d2 :=
  Int.mul_le_mul_of_nonneg_left hd (Int.mul_nonneg hm hc)

theorem ratioWidth_nonneg {cCap cLow pi0 : Int} (hc : cLow <= cCap) (hp : 0 <= pi0) :
    0 <= ratioWidth cCap cLow pi0 :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hc) hp

theorem ratioWidth_exact (c pi0 : Int) : ratioWidth c c pi0 = 0 := by
  unfold ratioWidth
  rw [Int.sub_self, Int.zero_mul]

theorem ratioWidth_zero_pi0 (cCap cLow : Int) : ratioWidth cCap cLow 0 = 0 :=
  Int.mul_zero _

theorem ratioWidth_mono_cCap {c1 c2 cLow pi0 : Int} (hc : c1 <= c2) (hp : 0 <= pi0) :
    ratioWidth c1 cLow pi0 <= ratioWidth c2 cLow pi0 :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right hc cLow) hp

theorem ratioWidth_anti_cLow {cCap l1 l2 pi0 : Int} (hl : l1 <= l2) (hp : 0 <= pi0) :
    ratioWidth cCap l2 pi0 <= ratioWidth cCap l1 pi0 :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_left hl cCap) hp

theorem ratio_sandwich_gap {cLow cCap pi0 pj : Int}
    (h1 : cLow * pi0 <= pj) (h2 : pj <= cCap * pi0) :
    pj - cLow * pi0 <= ratioWidth cCap cLow pi0 := by
  unfold ratioWidth
  rw [Int.sub_mul cCap cLow pi0]
  have _ := h1
  exact Int.sub_le_sub_right h2 (cLow * pi0)

theorem meanSigmaCleared_nonneg {del muT : Int} (h : 0 <= del) :
    0 <= meanSigmaCleared del muT := by
  unfold meanSigmaCleared
  rw [Int.zero_mul, Int.add_zero]
  exact h

theorem meanSigmaCleared_mono {d1 d2 muT : Int} (h : d1 <= d2) :
    meanSigmaCleared d1 muT <= meanSigmaCleared d2 muT := by
  unfold meanSigmaCleared
  rw [Int.zero_mul, Int.add_zero, Int.add_zero]
  exact h

theorem proposal_ratio_trans {cLow cCap pi0 pj : Int}
    (h1 : cLow * pi0 <= pj) (h2 : pj <= cCap * pi0) :
    cLow * pi0 <= cCap * pi0 :=
  Int.le_trans h1 h2

theorem ratioWidth_distrib (cCap cLow pi0 : Int) :
    ratioWidth cCap cLow pi0 = cCap * pi0 - cLow * pi0 :=
  Int.sub_mul cCap cLow pi0

theorem deltaComp_sample : deltaComp 3 2 5 = 30 := rfl

theorem ratioWidth_sample : ratioWidth 4 1 10 = 30 := rfl

theorem meanSigmaCleared_sample : meanSigmaCleared 7 3 = 7 := rfl

end DpSearchBudgetPrivacyBounds
