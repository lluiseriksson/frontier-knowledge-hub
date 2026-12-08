/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11665
  Eric Burns — Intrinsic Rates of Gamma-Ray Bursts Flux Selection
  (20 theorems, Init-only).
-/

namespace GrbIntrinsicRateFluxSelection

def detStep (L kappa pLim : Nat) : Nat :=
  if pLim <= L * kappa then 1 else 0

def dilDen (pi4 dlSq kCorr : Nat) : Nat := pi4 * dlSq * kCorr

theorem detStep_le_one (L kappa pLim : Nat) : detStep L kappa pLim <= 1 := by
  unfold detStep
  split <;> decide

theorem detStep_zero_lum {pLim : Nat} (hp : 0 < pLim) (kappa : Nat) :
    detStep 0 kappa pLim = 0 := by
  unfold detStep
  rw [Nat.zero_mul]
  split
  · next h => exact absurd h (Nat.not_le_of_gt hp)
  · rfl

theorem detStep_zero_kappa {pLim : Nat} (hp : 0 < pLim) (L : Nat) :
    detStep L 0 pLim = 0 := by
  unfold detStep
  rw [Nat.mul_zero]
  split
  · next h => exact absurd h (Nat.not_le_of_gt hp)
  · rfl

theorem detStep_zero_thresh (L kappa : Nat) : detStep L kappa 0 = 1 := by
  unfold detStep
  split
  · rfl
  · next hn => exact absurd (Nat.zero_le (L * kappa)) hn

theorem detStep_mono_lum {L1 L2 kappa pLim : Nat} (h : L1 <= L2) :
    detStep L1 kappa pLim <= detStep L2 kappa pLim := by
  unfold detStep
  have hm : L1 * kappa <= L2 * kappa := Nat.mul_le_mul_right kappa h
  split
  · next h1 =>
    split
    · exact Nat.le_refl 1
    · next hn2 => exact absurd (Nat.le_trans h1 hm) hn2
  · exact Nat.zero_le _

theorem detStep_mono_kappa {L k1 k2 pLim : Nat} (h : k1 <= k2) :
    detStep L k1 pLim <= detStep L k2 pLim := by
  unfold detStep
  have hm : L * k1 <= L * k2 := Nat.mul_le_mul_left L h
  split
  · next h1 =>
    split
    · exact Nat.le_refl 1
    · next hn2 => exact absurd (Nat.le_trans h1 hm) hn2
  · exact Nat.zero_le _

theorem detStep_anti_plim {L kappa p1 p2 : Nat} (h : p1 <= p2) :
    detStep L kappa p2 <= detStep L kappa p1 := by
  unfold detStep
  split
  · next h2 =>
    split
    · exact Nat.le_refl 1
    · next hn1 => exact absurd (Nat.le_trans h h2) hn1
  · exact Nat.zero_le _

theorem dilDen_pos {pi4 dlSq kCorr : Nat} (h1 : 0 < pi4) (h2 : 0 < dlSq) (h3 : 0 < kCorr) :
    0 < dilDen pi4 dlSq kCorr :=
  Nat.mul_pos (Nat.mul_pos h1 h2) h3

theorem dilDen_mono_dl {pi4 d1 d2 kCorr : Nat} (h : d1 <= d2) :
    dilDen pi4 d1 kCorr <= dilDen pi4 d2 kCorr :=
  Nat.mul_le_mul_right kCorr (Nat.mul_le_mul_left pi4 h)

theorem dilDen_mono_k {pi4 dlSq k1 k2 : Nat} (h : k1 <= k2) :
    dilDen pi4 dlSq k1 <= dilDen pi4 dlSq k2 :=
  Nat.mul_le_mul_left (pi4 * dlSq) h

theorem redshift_dilate_ge_one (z : Nat) : 1 <= 1 + z :=
  Nat.le_add_right 1 z

theorem redshift_dilate_pos (z : Nat) : 0 < 1 + z := by
  rw [Nat.add_comm 1 z]
  exact Nat.succ_pos z

theorem redshift_dilate_mono {z1 z2 : Nat} (h : z1 <= z2) : 1 + z1 <= 1 + z2 :=
  Nat.add_le_add_left h 1

theorem lum_threshold_cross {L kappa pLim : Nat} (_hk : 0 < kappa) (h : pLim <= L * kappa) :
    pLim / kappa <= L := by
  exact Nat.div_le_of_le_mul (Nat.le_trans h (Nat.mul_comm L kappa ▸ Nat.le_refl _))

theorem detStep_at_product (L kappa : Nat) : detStep L kappa (L * kappa) = 1 := by
  unfold detStep
  split
  · rfl
  · next hn => exact absurd (Nat.le_refl (L * kappa)) hn

theorem detStep_gt_zero {L kappa pLim : Nat} (h : pLim <= L * kappa) :
    0 < detStep L kappa pLim := by
  unfold detStep
  split
  · decide
  · next hn => exact absurd h hn

theorem dilDen_double_dl (pi4 dlSq kCorr : Nat) :
    dilDen pi4 (2 * dlSq) kCorr = 2 * dilDen pi4 dlSq kCorr := by
  unfold dilDen
  rw [Nat.mul_comm pi4 (2 * dlSq), Nat.mul_assoc 2 dlSq pi4]
  rw [Nat.mul_assoc 2 (dlSq * pi4) kCorr, Nat.mul_comm dlSq pi4]

theorem detStep_sample_hit : detStep 10 5 40 = 1 := rfl

theorem detStep_sample_miss : detStep 10 3 40 = 0 := rfl

theorem dilDen_sample : dilDen 12 4 2 = 96 := rfl

end GrbIntrinsicRateFluxSelection
