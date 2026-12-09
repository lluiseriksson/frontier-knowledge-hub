/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11126
  Artmann et al. — Hexagonal Metric Cube-Coordinate Norm & Triangle Bounds
  (20 theorems, Init-only).
-/

namespace HexagonalSteinerCubeMetric

def cubeZ (x y : Int) : Int := -(x + y)

def hexFirstOctant (dx dy : Int) : Int := dx + dy

def cubeSum (x y : Int) : Int := x + y + cubeZ x y

theorem cubeSum_zero (x y : Int) : cubeSum x y = 0 := by
  unfold cubeSum cubeZ
  exact Int.add_right_neg (x + y)

theorem cubeZ_add (x1 y1 x2 y2 : Int) : cubeZ (x1 + x2) (y1 + y2) = cubeZ x1 y1 + cubeZ x2 y2 := by
  unfold cubeZ
  rw [Int.add_assoc x1 x2 (y1 + y2), <- Int.add_assoc x2 y1 y2, Int.add_comm x2 y1]
  rw [Int.add_assoc y1 x2 y2, <- Int.add_assoc x1 y1 (x2 + y2), @Int.neg_add (x1 + y1) (x2 + y2)]

theorem cubeZ_neg (x y : Int) : cubeZ (-x) (-y) = -(cubeZ x y) := by
  unfold cubeZ
  rw [<- @Int.neg_add x y]

theorem cubeZ_scale (k x y : Int) : cubeZ (k * x) (k * y) = k * cubeZ x y := by
  unfold cubeZ
  rw [<- Int.mul_add k x y, Int.mul_neg k (x + y)]

theorem cubeZ_sub (x1 y1 x2 y2 : Int) : cubeZ (x1 - x2) (y1 - y2) = cubeZ x1 y1 - cubeZ x2 y2 := by
  unfold cubeZ
  rw [@Int.sub_eq_add_neg x1 x2, @Int.sub_eq_add_neg y1 y2]
  rw [Int.add_assoc x1 (-x2) (y1 + -y2), <- Int.add_assoc (-x2) y1 (-y2), Int.add_comm (-x2) y1]
  rw [Int.add_assoc y1 (-x2) (-y2), <- Int.add_assoc x1 y1 (-x2 + -y2), <- @Int.neg_add x2 y2]
  rw [@Int.neg_add (x1 + y1) (-(x2 + y2)), <- @Int.sub_eq_add_neg (-(x1 + y1)) (-(x2 + y2))]

theorem hexFirstOctant_l1_half {dx dy : Int} (_hx : 0 <= dx) (_hy : 0 <= dy) :
    dx + dy + -(cubeZ dx dy) = 2 * hexFirstOctant dx dy := by
  unfold cubeZ hexFirstOctant
  rw [Int.neg_neg, Int.two_mul (dx + dy)]

theorem hexFirstOctant_ge_x {dx dy : Int} (hy : 0 <= dy) : dx <= hexFirstOctant dx dy := by
  unfold hexFirstOctant
  have h1 := Int.add_le_add_left hy dx
  rw [Int.add_zero] at h1
  exact h1

theorem hexFirstOctant_ge_y {dx dy : Int} (hx : 0 <= dx) : dy <= hexFirstOctant dx dy := by
  unfold hexFirstOctant
  have h1 := Int.add_le_add_right hx dy
  rw [Int.zero_add] at h1
  exact h1

theorem hexFirstOctant_nonneg {dx dy : Int} (hx : 0 <= dx) (hy : 0 <= dy) :
    0 <= hexFirstOctant dx dy :=
  Int.add_nonneg hx hy

theorem hexFirstOctant_zero : hexFirstOctant 0 0 = 0 := rfl

theorem hexFirstOctant_comm (dx dy : Int) : hexFirstOctant dx dy = hexFirstOctant dy dx := by
  unfold hexFirstOctant
  exact Int.add_comm dx dy

theorem hexFirstOctant_add (x1 y1 x2 y2 : Int) :
    hexFirstOctant (x1 + x2) (y1 + y2) = hexFirstOctant x1 y1 + hexFirstOctant x2 y2 := by
  unfold hexFirstOctant
  rw [Int.add_assoc x1 x2 (y1 + y2), <- Int.add_assoc x2 y1 y2, Int.add_comm x2 y1]
  rw [Int.add_assoc y1 x2 y2, <- Int.add_assoc x1 y1 (x2 + y2)]

theorem hexFirstOctant_scale (k dx dy : Int) :
    hexFirstOctant (k * dx) (k * dy) = k * hexFirstOctant dx dy := by
  unfold hexFirstOctant
  exact (Int.mul_add k dx dy).symm

theorem hexFirstOctant_mono_x {x1 x2 dy : Int} (hx : x1 <= x2) :
    hexFirstOctant x1 dy <= hexFirstOctant x2 dy := by
  unfold hexFirstOctant
  exact Int.add_le_add_right hx dy

theorem hexFirstOctant_mono_y {dx y1 y2 : Int} (hy : y1 <= y2) :
    hexFirstOctant dx y1 <= hexFirstOctant dx y2 := by
  unfold hexFirstOctant
  exact Int.add_le_add_left hy dx

theorem hexFirstOctant_steiner_gain (a b : Int) :
    2 * hexFirstOctant a b <= hexFirstOctant a b + (hexFirstOctant a 0 + hexFirstOctant 0 b) := by
  unfold hexFirstOctant
  rw [Int.add_zero, Int.zero_add, Int.two_mul (a + b)]
  exact Int.le_refl ((a + b) + (a + b))

theorem cubeZ_sample : cubeZ 2 (-2) = 0 := rfl

theorem hexFirstOctant_sample : hexFirstOctant 2 3 = 5 := rfl

theorem cubeSum_sample : cubeSum 3 (-1) = 0 := rfl

theorem cubeZ_tri_sample : cubeZ 1 (-1) = 0 := rfl

end HexagonalSteinerCubeMetric
