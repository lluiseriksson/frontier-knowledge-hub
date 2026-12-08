/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11407
  Jackson et al. — Cosmic Birefringence Angle & Normalized Redshift Ratio
  (20 theorems, Init-only).
-/

namespace CosmicBirefringenceCrossesRatio

def birefNum (g phi0 phiZ : Int) : Int := g * (phi0 - phiZ)

def ratioDiff (phi0 phiZ : Int) : Int := phi0 - phiZ

def fRatioDiff (fy0 fyZ : Int) : Int := fy0 - fyZ

theorem birefNum_zero_z0 (g phi0 : Int) : birefNum g phi0 phi0 = 0 := by
  unfold birefNum
  rw [Int.sub_self, Int.mul_zero]

theorem birefNum_zero_g (phi0 phiZ : Int) : birefNum 0 phi0 phiZ = 0 := by
  unfold birefNum
  rw [Int.zero_mul]

theorem birefNum_nonneg {g phi0 phiZ : Int} (hg : 0 <= g) (hp : phiZ <= phi0) :
    0 <= birefNum g phi0 phiZ :=
  Int.mul_nonneg hg (Int.sub_nonneg_of_le hp)

theorem birefNum_mono_phi0 {g p1 p2 phiZ : Int} (hg : 0 <= g) (hp : p1 <= p2) :
    birefNum g p1 phiZ <= birefNum g p2 phiZ :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hp phiZ) hg

theorem birefNum_anti_phiZ {g phi0 z1 z2 : Int} (hg : 0 <= g) (hz : z1 <= z2) :
    birefNum g phi0 z2 <= birefNum g phi0 z1 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hz phi0) hg

theorem birefNum_antisymm (g a b : Int) : birefNum g a b = -(birefNum g b a) := by
  unfold birefNum
  rw [<- Int.neg_sub a b, Int.mul_neg, Int.neg_neg]

theorem birefNum_shift (g phi0 phiZ c : Int) :
    birefNum g (phi0 + c) (phiZ + c) = birefNum g phi0 phiZ := by
  unfold birefNum
  rw [Int.add_sub_add_right]

theorem birefNum_add_g (g1 g2 phi0 phiZ : Int) :
    birefNum (g1 + g2) phi0 phiZ = birefNum g1 phi0 phiZ + birefNum g2 phi0 phiZ :=
  Int.add_mul g1 g2 (phi0 - phiZ)

theorem birefNum_telescope (g a b c : Int) :
    birefNum g a b + birefNum g b c = birefNum g a c := by
  unfold birefNum
  rw [<- Int.mul_add g (a - b) (b - c)]
  have ht : (a - b) + (b - c) = a - c := by
    rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b c, @Int.sub_eq_add_neg a c]
    rw [Int.add_assoc a (-b) (b + -c), <- Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]
  rw [ht]

theorem ratioDiff_self (phi : Int) : ratioDiff phi phi = 0 := Int.sub_self phi

theorem ratioDiff_nonneg {phi0 phiZ : Int} (h : phiZ <= phi0) : 0 <= ratioDiff phi0 phiZ :=
  Int.sub_nonneg_of_le h

theorem ratioDiff_le_rec {phi0 phiZ phiRec : Int} (h : phiRec <= phiZ) :
    ratioDiff phi0 phiZ <= ratioDiff phi0 phiRec :=
  Int.sub_le_sub_left h phi0

theorem ratioDiff_telescope (a b c : Int) :
    ratioDiff a b + ratioDiff b c = ratioDiff a c := by
  unfold ratioDiff
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b c, @Int.sub_eq_add_neg a c]
  rw [Int.add_assoc a (-b) (b + -c), <- Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]

theorem fRatioDiff_at_rec (fy0 : Int) : fRatioDiff fy0 1 = fy0 - 1 := rfl

theorem fRatioDiff_at_zero (fy0 : Int) : fRatioDiff fy0 fy0 = 0 := Int.sub_self fy0

theorem fRatioDiff_nonneg {fy0 fyZ : Int} (h : fyZ <= fy0) : 0 <= fRatioDiff fy0 fyZ :=
  Int.sub_nonneg_of_le h

theorem ratio_cross_cancel (g phi0 phiZ phiRec : Int) :
    birefNum g phi0 phiZ * ratioDiff phi0 phiRec =
      birefNum g phi0 phiRec * ratioDiff phi0 phiZ := by
  unfold birefNum ratioDiff
  rw [Int.mul_assoc g (phi0 - phiZ) (phi0 - phiRec)]
  rw [Int.mul_comm (phi0 - phiZ) (phi0 - phiRec)]
  rw [<- Int.mul_assoc g (phi0 - phiRec) (phi0 - phiZ)]

theorem birefNum_sample : birefNum 3 10 4 = 18 := rfl

theorem ratioDiff_sample : ratioDiff 10 4 = 6 := rfl

theorem fRatioDiff_sample : fRatioDiff 5 1 = 4 := rfl

end CosmicBirefringenceCrossesRatio
