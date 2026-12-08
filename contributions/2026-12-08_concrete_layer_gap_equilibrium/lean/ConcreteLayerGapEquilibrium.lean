/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11428
  Zhang & Wan — 3D-Printed Concrete Interlayer Contact Gap & Equilibrium
  (20 theorems, Init-only).
-/

namespace ConcreteLayerGapEquilibrium

def normalGap3 (dx dy dz nx ny nz : Int) : Int := dx * nx + dy * ny + dz * nz

def vworkBalance (stress termLoad : Int) : Int := stress - termLoad

def tractionSum (divP rhoB : Int) : Int := divP + rhoB

theorem normalGap3_zero_disp (nx ny nz : Int) : normalGap3 0 0 0 nx ny nz = 0 := by
  unfold normalGap3
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem normalGap3_zero_normal (dx dy dz : Int) : normalGap3 dx dy dz 0 0 0 = 0 := by
  unfold normalGap3
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem normalGap3_z_axis (dx dy dz : Int) : normalGap3 dx dy dz 0 0 1 = dz := by
  unfold normalGap3
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.zero_add, Int.mul_one]

theorem normalGap3_nonneg {dx dy dz nx ny nz : Int}
    (h1 : 0 <= dx * nx) (h2 : 0 <= dy * ny) (h3 : 0 <= dz * nz) :
    0 <= normalGap3 dx dy dz nx ny nz :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem normalGap3_add_disp (dx1 dy1 dz1 dx2 dy2 dz2 nx ny nz : Int) :
    normalGap3 (dx1 + dx2) (dy1 + dy2) (dz1 + dz2) nx ny nz =
      normalGap3 dx1 dy1 dz1 nx ny nz + normalGap3 dx2 dy2 dz2 nx ny nz := by
  unfold normalGap3
  rw [Int.add_mul dx1 dx2 nx, Int.add_mul dy1 dy2 ny, Int.add_mul dz1 dz2 nz]
  have hxy : (dx1 * nx + dx2 * nx) + (dy1 * ny + dy2 * ny) =
      (dx1 * nx + dy1 * ny) + (dx2 * nx + dy2 * ny) := by
    rw [Int.add_assoc (dx1 * nx) (dx2 * nx) (dy1 * ny + dy2 * ny)]
    rw [Int.add_comm (dx2 * nx) (dy1 * ny + dy2 * ny)]
    rw [Int.add_assoc (dy1 * ny) (dy2 * ny) (dx2 * nx), Int.add_comm (dy2 * ny) (dx2 * nx)]
    rw [<- Int.add_assoc (dx1 * nx) (dy1 * ny) (dx2 * nx + dy2 * ny)]
  rw [hxy]
  rw [Int.add_assoc (dx1 * nx + dy1 * ny) (dx2 * nx + dy2 * ny) (dz1 * nz + dz2 * nz)]
  rw [Int.add_comm (dx2 * nx + dy2 * ny) (dz1 * nz + dz2 * nz)]
  rw [Int.add_assoc (dz1 * nz) (dz2 * nz) (dx2 * nx + dy2 * ny)]
  rw [Int.add_comm (dz2 * nz) (dx2 * nx + dy2 * ny)]
  rw [<- Int.add_assoc (dx1 * nx + dy1 * ny) (dz1 * nz) (dx2 * nx + dy2 * ny + dz2 * nz)]

theorem normalGap3_neg_disp (dx dy dz nx ny nz : Int) :
    normalGap3 (-dx) (-dy) (-dz) nx ny nz = -(normalGap3 dx dy dz nx ny nz) := by
  unfold normalGap3
  rw [Int.neg_mul dx nx, Int.neg_mul dy ny, Int.neg_mul dz nz]
  rw [<- @Int.neg_add (dx * nx) (dy * ny), <- @Int.neg_add (dx * nx + dy * ny) (dz * nz)]

theorem normalGap3_mono_dz {dx dy d1 d2 nx ny nz : Int} (hd : d1 <= d2) (hn : 0 <= nz) :
    normalGap3 dx dy d1 nx ny nz <= normalGap3 dx dy d2 nx ny nz :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hd hn) (dx * nx + dy * ny)

theorem vworkBalance_eq_zero {s l : Int} (h : s = l) : vworkBalance s l = 0 := by
  rw [vworkBalance, h, Int.sub_self]

theorem vworkBalance_antisymm (a b : Int) : vworkBalance a b = -(vworkBalance b a) := by
  unfold vworkBalance
  exact (Int.neg_sub b a).symm

theorem vworkBalance_nonneg {s l : Int} (h : l <= s) : 0 <= vworkBalance s l :=
  Int.sub_nonneg_of_le h

theorem tractionSum_equil {d b : Int} (h : d = -b) : tractionSum d b = 0 := by
  unfold tractionSum
  rw [h, Int.add_left_neg]

theorem tractionSum_comm (a b : Int) : tractionSum a b = tractionSum b a := Int.add_comm a b

theorem tractionSum_zero_body (d : Int) : tractionSum d 0 = d := Int.add_zero d

theorem tractionSum_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= tractionSum a b :=
  Int.add_nonneg ha hb

theorem tractionSum_add_layers (d1 b1 d2 b2 : Int) :
    tractionSum d1 b1 + tractionSum d2 b2 = tractionSum (d1 + d2) (b1 + b2) := by
  unfold tractionSum
  rw [Int.add_assoc d1 b1 (d2 + b2), Int.add_comm b1 (d2 + b2)]
  rw [Int.add_assoc d2 b2 b1, Int.add_comm b2 b1, <- Int.add_assoc d1 d2 (b1 + b2)]

theorem normalGap3_anti_diff (x2 x1 nx : Int) :
    normalGap3 (x2 - x1) 0 0 nx 0 0 = normalGap3 x2 0 0 nx 0 0 - normalGap3 x1 0 0 nx 0 0 := by
  unfold normalGap3
  rw [Int.zero_mul, Int.add_zero ((x2 - x1) * nx), Int.add_zero ((x2 - x1) * nx)]
  rw [Int.add_zero (x2 * nx), Int.add_zero (x2 * nx)]
  rw [Int.add_zero (x1 * nx), Int.add_zero (x1 * nx), Int.sub_mul x2 x1 nx]

theorem normalGap3_unit_x (dx : Int) : normalGap3 dx 0 0 1 0 0 = dx := by
  unfold normalGap3
  rw [Int.zero_mul, Int.add_zero (dx * 1), Int.add_zero (dx * 1), Int.mul_one]

theorem normalGap3_sample : normalGap3 2 3 4 1 2 3 = 20 := rfl

theorem vworkBalance_sample : vworkBalance 15 15 = 0 := rfl

theorem tractionSum_sample : tractionSum (-7) 7 = 0 := rfl

end ConcreteLayerGapEquilibrium
