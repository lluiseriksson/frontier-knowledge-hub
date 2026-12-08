/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11632
  Pistis et al. — PILOT Quasar Absorption Line SNR and Wavelength Centroid
  (20 theorems, Init-only).
-/

namespace PilotQuasarLineSnrCentroid

def deficit (scale flux : Int) : Int := scale - flux

def eqWidth2 (dlam w1 w2 : Int) : Int := dlam * (w1 + w2)

def centroidNum2 (lam1 lam2 w1 w2 : Int) : Int := lam1 * w1 + lam2 * w2

theorem deficit_nonneg {scale flux : Int} (h : flux <= scale) :
    0 <= deficit scale flux :=
  Int.sub_nonneg_of_le h

theorem deficit_continuum (scale : Int) : deficit scale scale = 0 :=
  Int.sub_self scale

theorem deficit_saturated (scale : Int) : deficit scale 0 = scale :=
  Int.sub_zero scale

theorem deficit_le_scale {scale flux : Int} (hf : 0 <= flux) :
    deficit scale flux <= scale := by
  unfold deficit
  rw [@Int.sub_eq_add_neg scale flux]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hf) scale
  rw [Int.add_zero] at h
  exact h

theorem deficit_anti_flux {scale f1 f2 : Int} (h : f1 <= f2) :
    deficit scale f2 <= deficit scale f1 :=
  Int.sub_le_sub_left h scale

theorem eqWidth2_zero_dlam (w1 w2 : Int) : eqWidth2 0 w1 w2 = 0 :=
  Int.zero_mul (w1 + w2)

theorem eqWidth2_zero_deficit (dlam : Int) : eqWidth2 dlam 0 0 = 0 := by
  unfold eqWidth2
  rw [Int.add_zero, Int.mul_zero]

theorem eqWidth2_comm (dlam w1 w2 : Int) :
    eqWidth2 dlam w1 w2 = eqWidth2 dlam w2 w1 := by
  unfold eqWidth2
  rw [Int.add_comm w1 w2]

theorem eqWidth2_nonneg {dlam w1 w2 : Int}
    (hd : 0 <= dlam) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= eqWidth2 dlam w1 w2 :=
  Int.mul_nonneg hd (Int.add_nonneg h1 h2)

theorem eqWidth2_mono_dlam {d1 d2 w1 w2 : Int}
    (hd : d1 <= d2) (hw : 0 <= w1 + w2) :
    eqWidth2 d1 w1 w2 <= eqWidth2 d2 w1 w2 :=
  Int.mul_le_mul_of_nonneg_right hd hw

theorem eqWidth2_mono_w {dlam w1a w1b w2a w2b : Int}
    (hd : 0 <= dlam) (h1 : w1a <= w1b) (h2 : w2a <= w2b) :
    eqWidth2 dlam w1a w2a <= eqWidth2 dlam w1b w2b :=
  Int.mul_le_mul_of_nonneg_left (Int.add_le_add h1 h2) hd

theorem centroidNum2_diag (lam w1 w2 : Int) :
    centroidNum2 lam lam w1 w2 = lam * (w1 + w2) := by
  unfold centroidNum2
  exact (Int.mul_add lam w1 w2).symm

theorem centroidNum2_lower {lam1 lam2 w1 w2 lmin : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : lmin <= lam1) (h2 : lmin <= lam2) :
    lmin * (w1 + w2) <= centroidNum2 lam1 lam2 w1 w2 := by
  rw [<- centroidNum2_diag lmin w1 w2]
  unfold centroidNum2
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hw1) (Int.mul_le_mul_of_nonneg_right h2 hw2)

theorem centroidNum2_upper {lam1 lam2 w1 w2 lmax : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : lam1 <= lmax) (h2 : lam2 <= lmax) :
    centroidNum2 lam1 lam2 w1 w2 <= lmax * (w1 + w2) := by
  rw [<- centroidNum2_diag lmax w1 w2]
  unfold centroidNum2
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hw1) (Int.mul_le_mul_of_nonneg_right h2 hw2)

theorem centroidNum2_swap (lam1 lam2 w1 w2 : Int) :
    centroidNum2 lam1 lam2 w1 w2 = centroidNum2 lam2 lam1 w2 w1 := by
  unfold centroidNum2
  exact Int.add_comm (lam1 * w1) (lam2 * w2)

theorem centroidNum2_zero_w2 (lam1 lam2 w1 : Int) :
    centroidNum2 lam1 lam2 w1 0 = lam1 * w1 := by
  unfold centroidNum2
  rw [Int.mul_zero, Int.add_zero]

theorem centroidNum2_shift (lam1 lam2 w1 w2 shift : Int) :
    centroidNum2 (lam1 + shift) (lam2 + shift) w1 w2
      = centroidNum2 lam1 lam2 w1 w2 + shift * (w1 + w2) := by
  unfold centroidNum2
  rw [Int.add_mul lam1 shift w1, Int.add_mul lam2 shift w2, Int.mul_add shift w1 w2]
  rw [Int.add_assoc (lam1 * w1) (shift * w1) (lam2 * w2 + shift * w2)]
  rw [Int.add_comm (shift * w1) (lam2 * w2 + shift * w2)]
  rw [Int.add_assoc (lam2 * w2) (shift * w2) (shift * w1), Int.add_comm (shift * w2) (shift * w1)]
  rw [<- Int.add_assoc (lam1 * w1) (lam2 * w2) (shift * w1 + shift * w2)]

theorem deficit_sample : deficit 10 3 = 7 := rfl

theorem eqWidth2_sample : eqWidth2 2 3 5 = 16 := rfl

theorem centroidNum2_sample : centroidNum2 4500 4502 1 3 = 18006 := rfl

end PilotQuasarLineSnrCentroid
