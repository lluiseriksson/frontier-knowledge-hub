-- HarmonicMapConservation.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09906

namespace HarmonicMapConservation

def shatahJ (ua ub pa pb : Int) : Int := ua * pb - ub * pa

def shatahRecon3 (u1 u2 u3 p1 p2 p3 : Int) : Int :=
  u1 * shatahJ u1 u1 p1 p1 + u2 * shatahJ u2 u1 p2 p1 + u3 * shatahJ u3 u1 p3 p1

def divPerp2 (d12 d21 : Int) : Int := d12 - d21

def jacobianDet2 (ux uy vx vy : Int) : Int := ux * vy - uy * vx

theorem lagrange_norm_unit_eq : (1 : Int) * 1 + 4 * 4 + 8 * 8 = 9 * 9 := rfl

theorem lagrange_norm_unit_eq2 : (2 : Int) * 2 + 3 * 3 + 6 * 6 = 7 * 7 := rfl

theorem shatahJ_diag_zero (u p : Int) :
    shatahJ u u p p = 0 := by
  dsimp [shatahJ]
  rw [Int.sub_self]

theorem shatahJ_antisymm (ua ub pa pb : Int) :
    shatahJ ub ua pb pa = -shatahJ ua ub pa pb := by
  dsimp [shatahJ]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm ub pa, Int.mul_comm ua pb, Int.add_comm]

theorem shatahJ_bilinear_u_add (ua va ub vb pa pb : Int) :
    shatahJ (ua + va) (ub + vb) pa pb = shatahJ ua ub pa pb + shatahJ va vb pa pb := by
  dsimp [shatahJ]
  rw [Int.add_mul, Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem shatahJ_bilinear_p_add (ua ub pa qa pb qb : Int) :
    shatahJ ua ub (pa + qa) (pb + qb) = shatahJ ua ub pa pb + shatahJ ua ub qa qb := by
  dsimp [shatahJ]
  rw [Int.mul_add, Int.mul_add, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem shatahJ_scale_u (k ua ub pa pb : Int) :
    shatahJ (k * ua) (k * ub) pa pb = k * shatahJ ua ub pa pb := by
  dsimp [shatahJ]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem shatahJ_scale_p (k ua ub pa pb : Int) :
    shatahJ ua ub (k * pa) (k * pb) = k * shatahJ ua ub pa pb := by
  dsimp [shatahJ]
  have h1 : ua * (k * pb) = k * (ua * pb) := by ac_rfl
  have h2 : ub * (k * pa) = k * (ub * pa) := by ac_rfl
  rw [h1, h2, Int.mul_sub]

theorem shatahRecon3_exact (u1 u2 u3 p1 p2 p3 : Int) :
    shatahRecon3 u1 u2 u3 p1 p2 p3 =
      (u1 * u1 + u2 * u2 + u3 * u3) * p1 - u1 * (u1 * p1 + u2 * p2 + u3 * p3) := by
  dsimp [shatahRecon3, shatahJ]
  rw [Int.sub_self, Int.mul_zero, Int.zero_add]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.mul_neg, Int.neg_add]
  have hm : ∀ a b : Int, a * (a * p1) = a * a * p1 := fun a _ => (Int.mul_assoc a a p1).symm
  have hx2 : u2 * (u1 * p2) = u1 * (u2 * p2) := by ac_rfl
  have hx3 : u3 * (u1 * p3) = u1 * (u3 * p3) := by ac_rfl
  rw [hm u2 p1, hm u3 p1, hx2, hx3]
  have ha : u2 * u2 * p1 + -(u1 * (u2 * p2)) + (u3 * u3 * p1 + -(u1 * (u3 * p3))) =
      (u2 * u2 * p1 + u3 * u3 * p1) + (-(u1 * (u2 * p2)) + -(u1 * (u3 * p3))) := by ac_rfl
  have h1 : u1 * (u1 * p1) = u1 * u1 * p1 := (Int.mul_assoc u1 u1 p1).symm
  have hsub : 0 = u1 * u1 * p1 + -(u1 * u1 * p1) := (Int.add_right_neg (u1 * u1 * p1)).symm
  rw [h1, ha]
  have hb : (u2 * u2 * p1 + u3 * u3 * p1) + (-(u1 * (u2 * p2)) + -(u1 * (u3 * p3))) + 0 =
      (u2 * u2 * p1 + u3 * u3 * p1) + (-(u1 * (u2 * p2)) + -(u1 * (u3 * p3))) := Int.add_zero _
  rw [← hb, hsub]
  ac_rfl

theorem shatahRecon3_on_unit_tangent (u1 u2 u3 p1 p2 p3 : Int)
    (hu : u1 * u1 + u2 * u2 + u3 * u3 = 1) (ht : u1 * p1 + u2 * p2 + u3 * p3 = 0) :
    shatahRecon3 u1 u2 u3 p1 p2 p3 = p1 := by
  rw [shatahRecon3_exact, hu, ht, Int.one_mul, Int.mul_zero, Int.sub_zero]

theorem shatahRecon3_zero_p1 (u1 u2 u3 p2 p3 : Int) :
    shatahRecon3 u1 u2 u3 0 p2 p3 = -(u1 * (u2 * p2 + u3 * p3)) := by
  rw [shatahRecon3_exact, Int.mul_zero, Int.mul_zero, Int.zero_add, Int.zero_sub]

theorem divPerp2_vanish_of_commute (d12 d21 : Int) (h : d12 = d21) :
    divPerp2 d12 d21 = 0 := by
  dsimp [divPerp2]
  rw [h, Int.sub_self]

theorem divPerp2_antisymm (d12 d21 : Int) :
    divPerp2 d21 d12 = -divPerp2 d12 d21 := by
  dsimp [divPerp2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem jacobianDet2_antisymm_rows (ux uy vx vy : Int) :
    jacobianDet2 vx vy ux uy = -jacobianDet2 ux uy vx vy := by
  dsimp [jacobianDet2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm vx uy, Int.mul_comm vy ux, Int.add_comm]

theorem jacobianDet2_antisymm_cols (ux uy vx vy : Int) :
    jacobianDet2 uy ux vy vx = -jacobianDet2 ux uy vx vy := by
  dsimp [jacobianDet2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm uy vx, Int.mul_comm ux vy, Int.add_comm]

theorem jacobianDet2_self_zero (ux uy : Int) :
    jacobianDet2 ux uy ux uy = 0 := by
  dsimp [jacobianDet2]
  rw [Int.mul_comm uy ux, Int.sub_self]

theorem jacobianDet2_scale_first (k ux uy vx vy : Int) :
    jacobianDet2 (k * ux) (k * uy) vx vy = k * jacobianDet2 ux uy vx vy := by
  dsimp [jacobianDet2]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem jacobianDet2_scale_second (k ux uy vx vy : Int) :
    jacobianDet2 ux uy (k * vx) (k * vy) = k * jacobianDet2 ux uy vx vy := by
  dsimp [jacobianDet2]
  have h1 : ux * (k * vy) = k * (ux * vy) := by ac_rfl
  have h2 : uy * (k * vx) = k * (uy * vx) := by ac_rfl
  rw [h1, h2, Int.mul_sub]

theorem jacobianDet2_col_zero (uy vy : Int) :
    jacobianDet2 0 uy 0 vy = 0 := by
  dsimp [jacobianDet2]
  rw [Int.zero_mul, Int.mul_zero, Int.sub_self]

theorem tangent_dot_normal_zero (u1 u2 u3 p1 p2 p3 e : Int)
    (ht : u1 * p1 + u2 * p2 + u3 * p3 = 0) :
    (u1 * u1 + u2 * u2 + u3 * u3) * e + (u1 * p1 + u2 * p2 + u3 * p3) =
      (u1 * u1 + u2 * u2 + u3 * u3) * e := by
  rw [ht, Int.add_zero]

end HarmonicMapConservation
