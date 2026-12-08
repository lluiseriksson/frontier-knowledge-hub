/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11207
  Ayón-Beato, Charmousis & Hassaine — Carter Metric Sigma & Null Frame Inversion
  (20 theorems, Init-only).
-/

namespace CarterKerrSchildMetricSplit

def sigma (cmu zr cr zmu : Int) : Int := cmu * zr - cr * zmu

def ksShiftNum (cmu dr0 dr : Int) : Int := cmu * cmu * (dr0 - dr)

def form1 (c z dt dphi : Int) : Int := c * dt - z * dphi

theorem cks_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem inv_dphi_exact (cmu zr cr zmu dt dphi : Int) :
    cmu * form1 cr zr dt dphi - cr * form1 cmu zmu dt dphi =
    -(sigma cmu zr cr zmu * dphi) := by
  unfold form1 sigma
  rw [Int.mul_sub cmu (cr * dt) (zr * dphi), Int.mul_sub cr (cmu * dt) (zmu * dphi)]
  rw [<- Int.mul_assoc cmu cr dt, <- Int.mul_assoc cr cmu dt, Int.mul_comm cmu cr]
  rw [<- Int.mul_assoc cmu zr dphi, <- Int.mul_assoc cr zmu dphi]
  rw [@Int.sub_eq_add_neg (cr * cmu * dt) (cmu * zr * dphi)]
  rw [@Int.sub_eq_add_neg (cr * cmu * dt) (cr * zmu * dphi)]
  rw [@Int.sub_eq_add_neg (cr * cmu * dt + -(cmu * zr * dphi)) (cr * cmu * dt + -(cr * zmu * dphi))]
  rw [@Int.neg_add (cr * cmu * dt) (-(cr * zmu * dphi)), Int.neg_neg (cr * zmu * dphi)]
  rw [Int.add_comm (-(cr * cmu * dt)) (cr * zmu * dphi)]
  rw [Int.add_assoc (cr * cmu * dt) (-(cmu * zr * dphi)) (cr * zmu * dphi + -(cr * cmu * dt))]
  rw [Int.add_comm (cr * zmu * dphi) (-(cr * cmu * dt))]
  rw [Int.add_comm (-(cmu * zr * dphi)) (-(cr * cmu * dt) + cr * zmu * dphi)]
  rw [<- Int.add_assoc (cr * cmu * dt) (-(cr * cmu * dt) + cr * zmu * dphi) (-(cmu * zr * dphi))]
  rw [<- Int.add_assoc (cr * cmu * dt) (-(cr * cmu * dt)) (cr * zmu * dphi)]
  rw [Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (cr * zmu * dphi) (cmu * zr * dphi)]
  rw [(Int.neg_sub (cmu * zr * dphi) (cr * zmu * dphi)).symm, <- Int.sub_mul (cmu * zr) (cr * zmu) dphi]

theorem inv_dt_exact (cmu zr cr zmu dt dphi : Int) :
    zr * form1 cmu zmu dt dphi - zmu * form1 cr zr dt dphi =
    sigma cmu zr cr zmu * dt := by
  unfold form1 sigma
  rw [Int.mul_sub zr (cmu * dt) (zmu * dphi), Int.mul_sub zmu (cr * dt) (zr * dphi)]
  rw [<- Int.mul_assoc zr cmu dt, Int.mul_comm zr cmu]
  rw [<- Int.mul_assoc zmu cr dt, Int.mul_comm zmu cr]
  rw [<- Int.mul_assoc zr zmu dphi, <- Int.mul_assoc zmu zr dphi, Int.mul_comm zr zmu]
  rw [@Int.sub_eq_add_neg (cmu * zr * dt) (zmu * zr * dphi)]
  rw [@Int.sub_eq_add_neg (cr * zmu * dt) (zmu * zr * dphi)]
  rw [@Int.sub_eq_add_neg (cmu * zr * dt + -(zmu * zr * dphi)) (cr * zmu * dt + -(zmu * zr * dphi))]
  rw [@Int.neg_add (cr * zmu * dt) (-(zmu * zr * dphi)), Int.neg_neg (zmu * zr * dphi)]
  rw [Int.add_assoc (cmu * zr * dt) (-(zmu * zr * dphi)) (-(cr * zmu * dt) + zmu * zr * dphi)]
  rw [Int.add_comm (-(cr * zmu * dt)) (zmu * zr * dphi)]
  rw [<- Int.add_assoc (-(zmu * zr * dphi)) (zmu * zr * dphi) (-(cr * zmu * dt))]
  rw [Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg (cmu * zr * dt) (cr * zmu * dt)]
  rw [<- Int.sub_mul (cmu * zr) (cr * zmu) dt]

theorem sigma_antisymm_sectors (cmu zr cr zmu : Int) :
    sigma cmu zr cr zmu = -(sigma cr zmu cmu zr) := by
  unfold sigma
  rw [Int.mul_comm cr zmu, Int.mul_comm cmu zr, (Int.neg_sub (zmu * cr) (zr * cmu)).symm]

theorem sigma_diag (c z : Int) : sigma c z c z = 0 := Int.sub_self (c * z)

theorem sigma_decoupled (c z : Int) : sigma c z 0 0 = c * z := by
  unfold sigma
  rw [Int.zero_mul, Int.sub_zero]

theorem sigma_even_signs (cmu zr cr zmu : Int) :
    sigma (-cmu) (-zr) (-cr) (-zmu) = sigma cmu zr cr zmu := by
  unfold sigma
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem sigma_pos {cmu zr cr zmu : Int} (h : cr * zmu + 1 <= cmu * zr) :
    1 <= sigma cmu zr cr zmu := by
  unfold sigma
  have hs := Int.sub_le_sub_right h (cr * zmu)
  rw [Int.add_comm (cr * zmu) 1, Int.add_sub_cancel] at hs
  exact hs

theorem ksShiftNum_flat_minkowski (cmu dr : Int) : ksShiftNum cmu dr dr = 0 := by
  unfold ksShiftNum
  rw [Int.sub_self, Int.mul_zero]

theorem ksShiftNum_nonneg {cmu dr0 dr : Int} (h : dr <= dr0) :
    0 <= ksShiftNum cmu dr0 dr :=
  Int.mul_nonneg (cks_sq_nonneg cmu) (Int.sub_nonneg_of_le h)

theorem ksShiftNum_even_cmu (cmu dr0 dr : Int) :
    ksShiftNum (-cmu) dr0 dr = ksShiftNum cmu dr0 dr := by
  unfold ksShiftNum
  rw [Int.neg_mul_neg]

theorem ksShiftNum_zero_cmu (dr0 dr : Int) : ksShiftNum 0 dr0 dr = 0 := by
  unfold ksShiftNum
  rw [Int.mul_zero 0, Int.zero_mul]

theorem ksShiftNum_mono_dr0 {cmu d1 d2 dr : Int} (h : d1 <= d2) :
    ksShiftNum cmu d1 dr <= ksShiftNum cmu d2 dr :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h dr) (cks_sq_nonneg cmu)

theorem ksShiftNum_anti_dr {cmu dr0 d1 d2 : Int} (h : d1 <= d2) :
    ksShiftNum cmu dr0 d2 <= ksShiftNum cmu dr0 d1 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left h dr0) (cks_sq_nonneg cmu)

theorem form1_zero_vec (c z : Int) : form1 c z 0 0 = 0 := by
  unfold form1
  rw [Int.mul_zero c, Int.mul_zero z, Int.sub_self]

theorem form1_even_coords (c z dt dphi : Int) : form1 c z (-dt) (-dphi) = -(form1 c z dt dphi) := by
  unfold form1
  rw [Int.mul_neg c dt, Int.mul_neg z dphi, @Int.sub_eq_add_neg (-(c * dt)) (-(z * dphi))]
  rw [Int.neg_neg, @Int.sub_eq_add_neg (c * dt) (z * dphi), @Int.neg_add (c * dt) (-(z * dphi))]
  rw [Int.neg_neg]

theorem form1_scale (k c z dt dphi : Int) : form1 c z (k * dt) (k * dphi) = k * form1 c z dt dphi := by
  unfold form1
  rw [Int.mul_sub k (c * dt) (z * dphi), <- Int.mul_assoc c k dt, Int.mul_comm c k, Int.mul_assoc k c dt]
  rw [<- Int.mul_assoc z k dphi, Int.mul_comm z k, Int.mul_assoc k z dphi]

theorem sigma_sample : sigma 1 5 2 1 = 3 := rfl

theorem ksShiftNum_sample : ksShiftNum 2 10 4 = 24 := rfl

theorem form1_sample : form1 2 5 3 (-1) = 11 := rfl

end CarterKerrSchildMetricSplit
