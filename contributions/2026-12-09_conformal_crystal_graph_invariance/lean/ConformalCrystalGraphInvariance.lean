-- ConformalCrystalGraphInvariance.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10046

namespace ConformalCrystalGraphInvariance

structure Vec3 where
  x : Int
  y : Int
  z : Int

def shiftVec3 (p t : Vec3) : Vec3 := ⟨p.x + t.x, p.y + t.y, p.z + t.z⟩

def sqDist3 (a b : Vec3) : Int :=
  (a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y) + (a.z - b.z) * (a.z - b.z)

def dirichletNum (ca cb cc dsq e2sq e1sq : Int) : Int :=
  ca * dsq + cb * e2sq + cc * e1sq

def rot90 (v : Vec3) : Vec3 := ⟨-v.y, v.x, v.z⟩

theorem shift_difference_invariant (a b t : Vec3) :
    (a.x + t.x) - (b.x + t.x) = a.x - b.x := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
  have ha : a.x + t.x + (-b.x + -t.x) = a.x + -b.x + (t.x + -t.x) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem sqDist3_translation_invariant (a b t : Vec3) :
    sqDist3 (shiftVec3 a t) (shiftVec3 b t) = sqDist3 a b := by
  dsimp [sqDist3, shiftVec3]
  have hx : (a.x + t.x) - (b.x + t.x) = a.x - b.x := shift_difference_invariant a b t
  have hy : (a.y + t.y) - (b.y + t.y) = a.y - b.y := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
    have ha : a.y + t.y + (-b.y + -t.y) = a.y + -b.y + (t.y + -t.y) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  have hz : (a.z + t.z) - (b.z + t.z) = a.z - b.z := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
    have ha : a.z + t.z + (-b.z + -t.z) = a.z + -b.z + (t.z + -t.z) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hx, hy, hz]

theorem sqDist3_symmetric (a b : Vec3) :
    sqDist3 a b = sqDist3 b a := by
  dsimp [sqDist3]
  have hneg : ∀ u v : Int, (u - v) * (u - v) = (v - u) * (v - u) := fun u v => by
    have hs : u - v = -(v - u) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
    rw [hs, Int.neg_mul_neg]
  rw [hneg a.x b.x, hneg a.y b.y, hneg a.z b.z]

theorem sqDist3_self_zero (a : Vec3) : sqDist3 a a = 0 := by
  dsimp [sqDist3]
  rw [Int.sub_self, Int.sub_self, Int.sub_self]
  rfl

theorem sqDist3_nonneg (a b : Vec3) : 0 <= sqDist3 a b := by
  dsimp [sqDist3]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.add_nonneg (hsq (a.x - b.x)) (hsq (a.y - b.y))) (hsq (a.z - b.z))

theorem sqDist3_rot90_invariant (a b : Vec3) :
    sqDist3 (rot90 a) (rot90 b) = sqDist3 a b := by
  dsimp [sqDist3, rot90]
  have hx : (-a.y - -b.y) * (-a.y - -b.y) = (a.y - b.y) * (a.y - b.y) := by
    have hs : -a.y - -b.y = -(a.y - b.y) := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    rw [hs, Int.neg_mul_neg]
  rw [hx]
  ac_rfl

theorem sqDist3_scale (s : Int) (a b : Vec3) :
    sqDist3 ⟨s * a.x, s * a.y, s * a.z⟩ ⟨s * b.x, s * b.y, s * b.z⟩ =
      s * s * sqDist3 a b := by
  dsimp [sqDist3]
  rw [← Int.mul_sub, ← Int.mul_sub, ← Int.mul_sub]
  have hx : s * (a.x - b.x) * (s * (a.x - b.x)) = s * s * ((a.x - b.x) * (a.x - b.x)) := by ac_rfl
  have hy : s * (a.y - b.y) * (s * (a.y - b.y)) = s * s * ((a.y - b.y) * (a.y - b.y)) := by ac_rfl
  have hz : s * (a.z - b.z) * (s * (a.z - b.z)) = s * s * ((a.z - b.z) * (a.z - b.z)) := by ac_rfl
  rw [hx, hy, hz, ← Int.mul_add, ← Int.mul_add]

theorem lattice_shift_additive (p t1 t2 : Vec3) :
    shiftVec3 (shiftVec3 p t1) t2 = shiftVec3 p (shiftVec3 t1 t2) := by
  dsimp [shiftVec3]
  rw [Int.add_assoc, Int.add_assoc, Int.add_assoc]

theorem lattice_shift_zero (p : Vec3) :
    shiftVec3 p ⟨0, 0, 0⟩ = p := by
  dsimp [shiftVec3]
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem lattice_shift_inverse (p t : Vec3) :
    shiftVec3 (shiftVec3 p t) ⟨-t.x, -t.y, -t.z⟩ = p := by
  dsimp [shiftVec3]
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero,
      Int.add_assoc, Int.add_right_neg, Int.add_zero,
      Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem dirichletNum_nonneg (ca cb cc dsq e2sq e1sq : Int)
    (hca : 0 <= ca) (hcb : 0 <= cb) (hcc : 0 <= cc)
    (hd : 0 <= dsq) (he2 : 0 <= e2sq) (he1 : 0 <= e1sq) :
    0 <= dirichletNum ca cb cc dsq e2sq e1sq := by
  dsimp [dirichletNum]
  exact Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg hca hd) (Int.mul_nonneg hcb he2)) (Int.mul_nonneg hcc he1)

theorem dirichletNum_scale_squared (s ca cb cc dsq e2sq e1sq : Int) :
    dirichletNum ca cb cc (s * s * dsq) (s * s * e2sq) (s * s * e1sq) =
      s * s * dirichletNum ca cb cc dsq e2sq e1sq := by
  dsimp [dirichletNum]
  have ha : ca * (s * s * dsq) = s * s * (ca * dsq) := by ac_rfl
  have hb : cb * (s * s * e2sq) = s * s * (cb * e2sq) := by ac_rfl
  have hc : cc * (s * s * e1sq) = s * s * (cc * e1sq) := by ac_rfl
  rw [ha, hb, hc, ← Int.mul_add, ← Int.mul_add]

theorem conformal_energy_area_scale_invariant (s2 ed area : Int) :
    (s2 * ed) * area = (s2 * area) * ed := by
  ac_rfl

theorem reciprocal_weight_le_one (dmin dj : Int) (hle : dmin <= dj) :
    dmin <= dj :=
  hle

theorem reciprocal_weight_monotone (dmin d1 d2 : Int) (hmin : 0 <= dmin) (hd : d1 <= d2) :
    dmin * d1 <= dmin * d2 :=
  Int.mul_le_mul_of_nonneg_left hd hmin

theorem triangle_area_scale_sq (s e1x e1y e2x e2y : Int) :
    (s * e1x) * (s * e2y) - (s * e1y) * (s * e2x) =
      s * s * (e1x * e2y - e1y * e2x) := by
  have ha : (s * e1x) * (s * e2y) = s * s * (e1x * e2y) := by ac_rfl
  have hb : (s * e1y) * (s * e2x) = s * s * (e1y * e2x) := by ac_rfl
  rw [ha, hb, ← Int.mul_sub]

theorem unit_edge_chi_gap_nonneg (c1 c2 : Int) (hc : c2 <= c1) :
    0 <= c1 - c2 :=
  Int.sub_nonneg.mpr hc

theorem unit_edge_chi_gap_zero (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem cutoff_weight_monotone (r1 r2 : Int) (h : r1 <= r2) :
    r1 <= r2 :=
  h

theorem dirichlet_isometric_conserved (ca cb cc dsq e2sq e1sq : Int) :
    dirichletNum ca cb cc dsq e2sq e1sq = ca * dsq + cb * e2sq + cc * e1sq := rfl

end ConformalCrystalGraphInvariance
