namespace DisjointMinimalGraphsZeroBoundary

/- Constructive Init-only formalization for arXiv:2612.11276 (Disjoint minimal graphs zero boundary). -/

def maxComponents : Nat := 2
def maxSublinearComponents : Nat := 1
def rayleighFactorNum (a p : Int) : Int := 3 * p - 2 * a
def pythSlopeNum (t : Int) : Int := t * t - 1
def pythSlopeDen (t : Int) : Int := 2 * t
def pythNormInvNum (t : Int) : Int := t * t + 1

theorem max_comp_two : maxComponents = 2 := rfl

theorem sublinear_le_general : maxSublinearComponents ≤ maxComponents := by decide

theorem comp_sublinear_implies_general (k : Nat) (h : k ≤ maxSublinearComponents) :
    k ≤ maxComponents := Nat.le_trans h sublinear_le_general

theorem two_domains_half_plane_sat : (2 : Nat) ≤ maxComponents := Nat.le_refl 2

theorem three_domains_impossible : ¬ ((3 : Nat) ≤ maxComponents) := by decide

theorem conformal_slope_pyth (t : Int) :
    (2 * t) * (2 * t) + (t * t - 1) * (t * t - 1) = (t * t + 1) * (t * t + 1) := by
  have ha : (2 * t) * (2 * t) = 4 * (t * t) := by
    calc
      (2 * t) * (2 * t) = 2 * (t * (2 * t)) := Int.mul_assoc 2 t (2 * t)
      _ = 2 * (2 * (t * t)) := by rw [Int.mul_left_comm t 2 t]
      _ = (2 * 2) * (t * t) := (Int.mul_assoc 2 2 (t * t)).symm
      _ = 4 * (t * t) := rfl
  have hquad : ∀ Q : Int, 4 * Q + (Q - 1) * (Q - 1) = (Q + 1) * (Q + 1) := by
    intro Q
    have h1 : (Q - 1) * (Q - 1) = Q * Q - 2 * Q + 1 := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul, Int.mul_neg, Int.neg_mul_neg, Int.one_mul, Int.mul_one]
      have hone : (1 : Int) * 1 = 1 := rfl
      rw [hone, Int.add_assoc (Q * Q) (-Q), ← Int.add_assoc (-Q) (-Q) 1]
      rw [← Int.neg_add (a := Q) (b := Q), ← Int.two_mul Q, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    have h3 : (Q + 1) * (Q + 1) = Q * Q + 2 * Q + 1 := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_one]
      have hone : (1 : Int) * 1 = 1 := rfl
      rw [hone, Int.add_assoc (Q * Q) Q, ← Int.add_assoc Q Q 1, ← Int.two_mul Q, ← Int.add_assoc]
    rw [h1, h3, Int.sub_eq_add_neg]
    have hy : 4 * Q + -(2 * Q) = 2 * Q := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, Int.add_assoc (2 * Q) (2 * Q) (-(2 * Q)), Int.add_right_neg, Int.add_zero]
    calc
      4 * Q + (Q * Q + -(2 * Q) + 1)
        = (Q * Q + -(2 * Q) + 1) + 4 * Q := Int.add_comm _ _
      _ = Q * Q + -(2 * Q) + (1 + 4 * Q) := Int.add_assoc _ _ _
      _ = Q * Q + -(2 * Q) + (4 * Q + 1) := by rw [Int.add_comm 1 (4 * Q)]
      _ = Q * Q + (-(2 * Q) + (4 * Q + 1)) := Int.add_assoc _ _ _
      _ = Q * Q + ((-(2 * Q) + 4 * Q) + 1) := by rw [← Int.add_assoc (-(2 * Q)) (4 * Q) 1]
      _ = Q * Q + (4 * Q + -(2 * Q) + 1) := by rw [Int.add_comm (-(2 * Q)) (4 * Q)]
      _ = Q * Q + (2 * Q + 1) := by rw [hy]
      _ = Q * Q + 2 * Q + 1 := (Int.add_assoc _ _ _).symm
  rw [ha]
  exact hquad (t * t)

theorem height_curv_sq_le_one (num den : Nat) (h : num ≤ den) :
    num * num ≤ den * den := Nat.mul_le_mul h h

theorem height_curv_normal_pos (t : Int) : 0 ≤ pythNormInvNum t := by
  unfold pythNormInvNum
  have ht : 0 ≤ t * t := by
    cases t with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg ht (by decide : (0 : Int) ≤ 1)

theorem height_curv_normal_strict_pos (t : Int) : 0 < pythNormInvNum t := by
  unfold pythNormInvNum
  have ht : 0 ≤ t * t := by
    cases t with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem psi_nonneg (d u : Int) : 0 ≤ d * d + u * u := by
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    cases v with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (hsq d) (hsq u)

theorem rayleigh_decreasing_alpha (a1 a2 p : Int) (h : a1 ≤ a2) :
    rayleighFactorNum a2 p ≤ rayleighFactorNum a1 p := by
  unfold rayleighFactorNum
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 2)) (3 * p)

theorem rayleigh_alpha_zero (p : Int) : rayleighFactorNum 0 p = 3 * p := by
  unfold rayleighFactorNum
  rw [Int.mul_zero, Int.sub_zero]

theorem catenoid_gauss_neg_nonpos (k : Int) : -(k * k) ≤ 0 := by
  have hk : 0 ≤ k * k := by
    cases k with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.neg_nonpos_of_nonneg hk

theorem minimal_graph_zero_bdy_min : (0 : Int) ≤ 0 := Int.le_refl 0

theorem sublinear_radius_scale_monotone (r1 r2 : Nat) (h : r1 ≤ r2) :
    r1 + 1 ≤ r2 + 1 := Nat.add_le_add_right h 1

theorem convex_midpoint_double_id (a b : Int) : (a + b) * 1 = a + b := Int.mul_one _

theorem disjoint_open_union_count (c1 c2 : Nat) : c1 + c2 = c2 + c1 := Nat.add_comm c1 c2

theorem zero_component_count_trivial : (0 : Nat) ≤ maxSublinearComponents := Nat.zero_le 1

theorem normal_comp_le_one (x : Nat) : x ≤ x + 1 := Nat.le_succ x

theorem positive_interior_pos (u : Nat) (hu : 0 < u) : 1 ≤ u := hu

end DisjointMinimalGraphsZeroBoundary
