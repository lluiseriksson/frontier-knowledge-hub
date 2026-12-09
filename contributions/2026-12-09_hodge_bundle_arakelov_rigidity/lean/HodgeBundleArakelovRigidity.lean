-- HodgeBundleArakelovRigidity.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10067

namespace HodgeBundleArakelovRigidity

def logEulerNeg (gC dPts : Int) : Int := 2 * gC - 2 + dPts

def arakelovNum (g gC dPts : Int) : Int := g * logEulerNeg gC dPts

def arakelovSatisfied (deg g gC dPts : Int) : Prop :=
  2 * deg <= arakelovNum g gC dPts

def selfDualDeg (degE : Int) : Int := degE + (-degE)

def selfDualRank (g : Int) : Int := g + g

theorem logEulerNeg_pos_genus_ge1 (gC dPts : Int) (hg : 1 <= gC) (hd : 1 <= dPts) :
    0 < logEulerNeg gC dPts := by
  dsimp [logEulerNeg]
  have h2g : 2 <= 2 * gC := by
    have hm := Int.mul_le_mul_of_nonneg_left hg (by decide : (0 : Int) <= 2)
    simpa [Int.mul_one] using hm
  have hnn : 0 <= 2 * gC - 2 := Int.sub_nonneg.mpr h2g
  exact Int.add_pos_of_nonneg_of_pos hnn hd

theorem logEulerNeg_pos_genus2 (gC dPts : Int) (hg : 2 <= gC) (hd : 0 <= dPts) :
    0 < logEulerNeg gC dPts := by
  dsimp [logEulerNeg]
  have h4 : 4 <= 2 * gC := by
    have hm := Int.mul_le_mul_of_nonneg_left hg (by decide : (0 : Int) <= 2)
    have h22 : (2 : Int) * 2 = 4 := rfl
    rw [h22] at hm
    exact hm
  have h2pos : 0 < 2 * gC - 2 :=
    Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 4) h4)
  exact Int.add_pos_of_pos_of_nonneg h2pos hd

theorem logEulerNeg_pos_genus0_three_pts (dPts : Int) (hd : 3 <= dPts) :
    0 < logEulerNeg 0 dPts := by
  dsimp [logEulerNeg]
  have hsub : 0 < dPts - 2 :=
    Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) hd)
  rw [Int.add_comm, ← Int.sub_eq_add_neg]
  exact hsub

theorem logEulerNeg_monotone_pts (gC d1 d2 : Int) (hd : d1 <= d2) :
    logEulerNeg gC d1 <= logEulerNeg gC d2 := by
  dsimp [logEulerNeg]
  exact Int.add_le_add_left hd (2 * gC - 2)

theorem logEulerNeg_step_pt (gC dPts : Int) :
    logEulerNeg gC (dPts + 1) = logEulerNeg gC dPts + 1 := by
  dsimp [logEulerNeg]
  ac_rfl

theorem logEulerNeg_genus_step (gC dPts : Int) :
    logEulerNeg (gC + 1) dPts = logEulerNeg gC dPts + 2 := by
  dsimp [logEulerNeg]
  rw [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem arakelovNum_nonneg (g gC dPts : Int) (hg : 0 <= g) (he : 0 <= logEulerNeg gC dPts) :
    0 <= arakelovNum g gC dPts :=
  Int.mul_nonneg hg he

theorem arakelovNum_pos (g gC dPts : Int) (hg : 0 < g) (he : 0 < logEulerNeg gC dPts) :
    0 < arakelovNum g gC dPts :=
  Int.mul_pos hg he

theorem arakelovNum_monotone_pts (g gC d1 d2 : Int) (hg : 0 <= g) (hd : d1 <= d2) :
    arakelovNum g gC d1 <= arakelovNum g gC d2 := by
  dsimp [arakelovNum]
  exact Int.mul_le_mul_of_nonneg_left (logEulerNeg_monotone_pts gC d1 d2 hd) hg

theorem arakelovNum_monotone_rank (g1 g2 gC dPts : Int) (hg : g1 <= g2) (he : 0 <= logEulerNeg gC dPts) :
    arakelovNum g1 gC dPts <= arakelovNum g2 gC dPts := by
  dsimp [arakelovNum]
  exact Int.mul_le_mul_of_nonneg_right hg he

theorem arakelovNum_additive_pts (g gC d1 d2 : Int) :
    arakelovNum g gC (d1 + d2) - arakelovNum g gC d1 = g * d2 := by
  dsimp [arakelovNum, logEulerNeg]
  have ha : 2 * gC - 2 + (d1 + d2) = (2 * gC - 2 + d1) + d2 := by ac_rfl
  rw [ha, Int.mul_add, Int.sub_eq_add_neg]
  have hb : g * (2 * gC - 2 + d1) + g * d2 + -(g * (2 * gC - 2 + d1)) =
      (g * (2 * gC - 2 + d1) + -(g * (2 * gC - 2 + d1))) + g * d2 := by ac_rfl
  rw [hb, Int.add_right_neg, Int.zero_add]

theorem arakelovSatisfied_zero_deg (g gC dPts : Int) (hnn : 0 <= arakelovNum g gC dPts) :
    arakelovSatisfied 0 g gC dPts := by
  dsimp [arakelovSatisfied]
  exact hnn

theorem arakelovSatisfied_monotone_deg (d1 d2 g gC dPts : Int)
    (hle : d1 <= d2) (hsat : arakelovSatisfied d2 g gC dPts) :
    arakelovSatisfied d1 g gC dPts := by
  dsimp [arakelovSatisfied] at hsat ⊢
  have hm := Int.mul_le_mul_of_nonneg_left hle (by decide : (0 : Int) <= 2)
  exact Int.le_trans hm hsat

theorem arakelovSatisfied_preserved_add_pts (deg g gC d1 d2 : Int)
    (hg : 0 <= g) (hd : d1 <= d2) (hsat : arakelovSatisfied deg g gC d1) :
    arakelovSatisfied deg g gC d2 := by
  dsimp [arakelovSatisfied] at hsat ⊢
  exact Int.le_trans hsat (arakelovNum_monotone_pts g gC d1 d2 hg hd)

theorem selfDualDeg_zero (degE : Int) : selfDualDeg degE = 0 :=
  Int.add_right_neg degE

theorem selfDualRank_two_mul (g : Int) : selfDualRank g = 2 * g := by
  dsimp [selfDualRank]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem selfDualRank_pos (g : Int) (hg : 0 < g) : 0 < selfDualRank g :=
  Int.add_pos hg hg

theorem arakelov_trivial_elliptic_zero_boundary (deg : Int) (hd : deg <= 0) :
    arakelovSatisfied deg 1 1 0 := by
  dsimp [arakelovSatisfied, arakelovNum, logEulerNeg]
  have hm := Int.mul_le_mul_of_nonneg_left hd (by decide : (0 : Int) <= 2)
  rwa [Int.mul_zero] at hm

theorem kodaira_spencer_split_deg (degE rk : Int) (h : degE = 0) :
    degE + rk - rk = 0 := by
  rw [h, Int.zero_add, Int.sub_self]

theorem genus_one_arakelov_sharp_example :
    arakelovSatisfied 1 2 1 1 := by
  dsimp [arakelovSatisfied, arakelovNum, logEulerNeg]
  decide

end HodgeBundleArakelovRigidity
