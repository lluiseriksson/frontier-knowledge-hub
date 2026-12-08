/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11489
  Wu et al. — CyclePair-EF Cardiac Cycle Prototype Projection & Ordering
  (20 theorems, Init-only).
-/

namespace CyclePairEfProjectionBounds

def projNum (z pL a : Int) : Int := (z - pL) * a

def projDen (a : Int) : Int := a * a

def perMid2 (zI zD : Int) : Int := zI + zD

def volDiffOk (vL vR dv : Int) : Int := dv - (if vR <= vL then vL - vR else vR - vL)

theorem cp_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem projNum_at_left (pL a : Int) : projNum pL pL a = 0 := by
  unfold projNum
  rw [Int.sub_self, Int.zero_mul]

theorem projNum_at_right (pL pR : Int) :
    projNum pR pL (pR - pL) = projDen (pR - pL) := rfl

theorem projNum_shift (z pL a c : Int) :
    projNum (z + c) (pL + c) a = projNum z pL a := by
  unfold projNum
  rw [Int.add_sub_add_right z c pL]

theorem projNum_nonneg_of_ge {z pL a : Int} (hz : pL <= z) (ha : 0 <= a) :
    0 <= projNum z pL a :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hz) ha

theorem projNum_le_den {z pL pR : Int} (hp : pL <= pR) (hz : z <= pR) :
    projNum z pL (pR - pL) <= projDen (pR - pL) :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right hz pL) (Int.sub_nonneg_of_le hp)

theorem projNum_mono_z {z1 z2 pL a : Int} (ha : 0 <= a) (h : z1 <= z2) :
    projNum z1 pL a <= projNum z2 pL a :=
  Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_right h pL) ha

theorem projDen_nonneg (a : Int) : 0 <= projDen a := cp_sq_nonneg a

theorem projDen_even (a : Int) : projDen (-a) = projDen a := by
  unfold projDen
  exact Int.neg_mul_neg a a

theorem perMid2_comm (zI zD : Int) : perMid2 zI zD = perMid2 zD zI :=
  Int.add_comm zI zD

theorem perMid2_diag (z : Int) : perMid2 z z = 2 * z := (Int.two_mul z).symm

theorem perMid2_lower {zI zD : Int} (h : zI <= zD) : 2 * zI <= perMid2 zI zD := by
  unfold perMid2
  rw [Int.two_mul zI]
  exact Int.add_le_add_left h zI

theorem perMid2_upper {zI zD : Int} (h : zI <= zD) : perMid2 zI zD <= 2 * zD := by
  unfold perMid2
  rw [Int.two_mul zD]
  exact Int.add_le_add_right h zD

theorem perMid2_mono_I {a b zD : Int} (h : a <= b) : perMid2 a zD <= perMid2 b zD :=
  Int.add_le_add_right h zD

theorem volDiffOk_diag (v dv : Int) : volDiffOk v v dv = dv := by
  unfold volDiffOk
  split
  · rw [Int.sub_self, Int.sub_zero]
  · next hn => exact absurd (Int.le_refl v) hn

theorem volDiffOk_nonneg_of_eq {vL vR dv : Int} (h : vL = vR) (hd : 0 <= dv) :
    0 <= volDiffOk vL vR dv := by
  rw [h, volDiffOk_diag]
  exact hd

theorem phase_order_trans {r1 r2 r3 : Int} (h1 : r1 < r2) (h2 : r2 < r3) : r1 < r3 :=
  Int.lt_trans h1 h2

theorem projNum_sample : projNum 7 2 5 = 25 := rfl

theorem projDen_sample : projDen 5 = 25 := rfl

theorem perMid2_sample : perMid2 4 6 = 10 := rfl

end CyclePairEfProjectionBounds
