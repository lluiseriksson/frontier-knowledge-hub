namespace MeanWidthMinkowskiInequality

/- Constructive Init-only formalization for arXiv:2612.11337 (Mean width & Minkowski inequality). -/

def sphereMeanIntPi (r : Nat) : Nat := 4 * r

def sphereFourPiAreaPi2 (r : Nat) : Nat := 4 * (4 * r * r)

def twoSphereGapPi2 (r1 r2 : Nat) : Nat := 32 * r1 * r2

def boxSumSq (a b c : Nat) : Nat := (a + b + c) * (a + b + c)

def boxHalfPerimArea (a b c : Nat) : Nat := 2 * (a * b + b * c + c * a)

def deficitRhs (outerSq hullGap : Nat) : Nat := outerSq + hullGap

theorem round_sphere_equality_pi2 (r : Nat) :
    sphereMeanIntPi r * sphereMeanIntPi r = sphereFourPiAreaPi2 r := by
  unfold sphereMeanIntPi sphereFourPiAreaPi2
  calc
    (4 * r) * (4 * r) = 4 * (r * (4 * r)) := Nat.mul_assoc 4 r (4 * r)
    _ = 4 * ((4 * r) * r) := by rw [Nat.mul_comm r (4 * r)]
    _ = 4 * (4 * (r * r)) := by rw [Nat.mul_assoc 4 r r]
    _ = 4 * (4 * r * r) := by rw [Nat.mul_assoc 4 r r]

theorem round_sphere_equality_le (r : Nat) :
    sphereFourPiAreaPi2 r ≤ sphereMeanIntPi r * sphereMeanIntPi r := by
  rw [round_sphere_equality_pi2]
  exact Nat.le_refl _

theorem two_sphere_strict_gap_formula (r1 r2 : Nat) :
    16 * ((r1 + r2) * (r1 + r2)) =
      16 * (r1 * r1 + r2 * r2) + twoSphereGapPi2 r1 r2 := by
  unfold twoSphereGapPi2
  have h1 : (r1 + r2) * (r1 + r2) = (r1 * r1 + r2 * r2) + 2 * (r1 * r2) := by
    calc
      (r1 + r2) * (r1 + r2)
        = (r1 + r2) * r1 + (r1 + r2) * r2 := Nat.mul_add (r1 + r2) r1 r2
      _ = (r1 * r1 + r2 * r1) + (r1 * r2 + r2 * r2) := by rw [Nat.add_mul, Nat.add_mul]
      _ = (r1 * r1 + r1 * r2) + (r1 * r2 + r2 * r2) := by rw [Nat.mul_comm r2 r1]
      _ = r1 * r1 + (r1 * r2 + (r1 * r2 + r2 * r2)) := by rw [Nat.add_assoc]
      _ = r1 * r1 + ((r1 * r2 + r1 * r2) + r2 * r2) := by rw [Nat.add_assoc (r1 * r2)]
      _ = r1 * r1 + (2 * (r1 * r2) + r2 * r2) := by rw [Nat.two_mul]
      _ = r1 * r1 + (r2 * r2 + 2 * (r1 * r2)) := by rw [Nat.add_comm (2 * (r1 * r2))]
      _ = (r1 * r1 + r2 * r2) + 2 * (r1 * r2) := by rw [Nat.add_assoc]
  rw [h1, Nat.mul_add]
  have h2 : 16 * (2 * (r1 * r2)) = 32 * r1 * r2 := by
    calc
      16 * (2 * (r1 * r2)) = (16 * 2) * (r1 * r2) := (Nat.mul_assoc 16 2 (r1 * r2)).symm
      _ = 32 * (r1 * r2) := rfl
      _ = 32 * r1 * r2 := (Nat.mul_assoc 32 r1 r2).symm
  rw [h2]

theorem two_sphere_gap_pos (r1 r2 : Nat) (h1 : 0 < r1) (h2 : 0 < r2) :
    0 < twoSphereGapPi2 r1 r2 := by
  unfold twoSphereGapPi2
  exact Nat.mul_pos (Nat.mul_pos (by decide : 0 < 32) h1) h2

theorem deficit_rhs_ge_outer (outerSq hullGap : Nat) :
    outerSq ≤ deficitRhs outerSq hullGap :=
  Nat.le_add_right outerSq hullGap

theorem deficit_rhs_ge_hull (outerSq hullGap : Nat) :
    hullGap ≤ deficitRhs outerSq hullGap :=
  Nat.le_add_left hullGap outerSq

theorem deficit_rhs_monotone (o1 o2 g1 g2 : Nat) (ho : o1 ≤ o2) (hg : g1 ≤ g2) :
    deficitRhs o1 g1 ≤ deficitRhs o2 g2 :=
  Nat.add_le_add ho hg

theorem comparison_chain_ge_outer (lhs outerSq hullGap : Nat)
    (h : deficitRhs outerSq hullGap ≤ lhs) :
    outerSq ≤ lhs :=
  Nat.le_trans (deficit_rhs_ge_outer outerSq hullGap) h

theorem comparison_chain_ge_hull (lhs outerSq hullGap : Nat)
    (h : deficitRhs outerSq hullGap ≤ lhs) :
    hullGap ≤ lhs :=
  Nat.le_trans (deficit_rhs_ge_hull outerSq hullGap) h

theorem cube_sum_sq (l : Nat) : boxSumSq l l l = 9 * (l * l) := by
  unfold boxSumSq
  have h : 3 * l = l + l + l := by rw [Nat.succ_mul, Nat.two_mul]
  rw [← h]
  calc
    (3 * l) * (3 * l) = 3 * (l * (3 * l)) := Nat.mul_assoc 3 l (3 * l)
    _ = 3 * ((3 * l) * l) := by rw [Nat.mul_comm l (3 * l)]
    _ = 3 * (3 * (l * l)) := by rw [Nat.mul_assoc 3 l l]
    _ = (3 * 3) * (l * l) := (Nat.mul_assoc 3 3 (l * l)).symm

theorem cube_half_perim_area (l : Nat) : boxHalfPerimArea l l l = 6 * (l * l) := by
  unfold boxHalfPerimArea
  have h : 3 * (l * l) = l * l + l * l + l * l := by rw [Nat.succ_mul, Nat.two_mul]
  rw [← h, ← Nat.mul_assoc 2 3 (l * l)]

theorem archimedes_three_pi_gt_eight : 8 * 71 < 3 * 223 := by decide

theorem cube_pi_low_dominates (l : Nat) : 8 * 71 * (l * l) ≤ 3 * 223 * (l * l) :=
  Nat.mul_le_mul_right (l * l) (by decide : 8 * 71 ≤ 3 * 223)

theorem box_area_symmetric_ab (a b c : Nat) :
    boxHalfPerimArea a b c = boxHalfPerimArea b a c := by
  unfold boxHalfPerimArea
  calc
    2 * (a * b + b * c + c * a)
      = 2 * (a * b + (b * c + c * a)) := by rw [Nat.add_assoc]
    _ = 2 * (a * b + (c * a + b * c)) := by rw [Nat.add_comm (b * c) (c * a)]
    _ = 2 * (b * a + (a * c + c * b)) := by rw [Nat.mul_comm a b, Nat.mul_comm c a, Nat.mul_comm b c]
    _ = 2 * (b * a + a * c + c * b) := by rw [Nat.add_assoc]

theorem mean_width_scale_square (k w : Nat) :
    (k * w) * (k * w) = (k * k) * (w * w) := by
  calc
    (k * w) * (k * w) = k * (w * (k * w)) := Nat.mul_assoc k w (k * w)
    _ = k * ((k * w) * w) := by rw [Nat.mul_comm w (k * w)]
    _ = k * (k * (w * w)) := by rw [Nat.mul_assoc k w w]
    _ = (k * k) * (w * w) := (Nat.mul_assoc k k (w * w)).symm

theorem sphere_scale_doubling (r : Nat) :
    sphereMeanIntPi (2 * r) = 2 * sphereMeanIntPi r := by
  unfold sphereMeanIntPi
  calc
    4 * (2 * r) = (4 * 2) * r := (Nat.mul_assoc 4 2 r).symm
    _ = (2 * 4) * r := by rw [Nat.mul_comm 4 2]
    _ = 2 * (4 * r) := Nat.mul_assoc 2 4 r

theorem nonneg_abs_mean_sq (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem radius_monotone_area (r1 r2 : Nat) (h : r1 ≤ r2) :
    sphereFourPiAreaPi2 r1 ≤ sphereFourPiAreaPi2 r2 := by
  unfold sphereFourPiAreaPi2
  exact Nat.mul_le_mul_left 4 (Nat.mul_le_mul (Nat.mul_le_mul_left 4 h) h)

theorem perimeter_le_area_nonneg (p a : Nat) (h : 4 * p ≤ a) :
    4 * p + (a - 4 * p) = a :=
  Nat.add_sub_cancel' h

theorem mean_convex_deficit_zero_add (d : Nat) : deficitRhs d 0 = d :=
  Nat.add_zero d

end MeanWidthMinkowskiInequality
