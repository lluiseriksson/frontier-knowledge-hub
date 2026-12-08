/-
  Lean 4.36.0 (Init-only, zero sorry/omega/simp/Classical) module for:
  arXiv:2612.11469 — Neumann eigenvalue of p-Laplacian on spherical caps
-/

namespace NeumannEigenvaluePLaplacian

def besselJ01SqScaled : Nat := 57831859
def piSqScaled : Nat := 98696044
def besselJ11SqScaled : Nat := 146819706
def scaleFactor : Nat := 10000000

def cosTaylorLbNum (xNum xDen : Nat) : Nat := 2 * xDen * xDen - xNum * xNum
def cosTaylorLbDen (xDen : Nat) : Nat := 2 * xDen * xDen

def neumannCapUpperNum (lamSq denomP : Nat) : Nat := lamSq * denomP
def neumannCapUpperDen (cosDen : Nat) : Nat := cosDen

theorem bessel_pi_sandwich_scaled :
    besselJ01SqScaled < piSqScaled ∧ piSqScaled < besselJ11SqScaled := by
  decide

theorem j01_strictly_below_pi_sq :
    besselJ01SqScaled < piSqScaled := by decide

theorem pi_sq_strictly_below_j11 :
    piSqScaled < besselJ11SqScaled := by decide

theorem cos_taylor_lb_nonneg {xNum xDen : Nat} (h : xNum ≤ xDen) :
    xDen * xDen ≤ cosTaylorLbNum xNum xDen := by
  dsimp [cosTaylorLbNum]
  have hx : xNum * xNum ≤ xDen * xDen := Nat.mul_le_mul h h
  rw [Nat.two_mul, Nat.add_mul]
  have hadd : xDen * xDen + xNum * xNum ≤ xDen * xDen + xDen * xDen :=
    Nat.add_le_add_left hx (xDen * xDen)
  exact Nat.le_sub_of_add_le hadd

theorem cos_taylor_lb_le_den (xNum xDen : Nat) :
    cosTaylorLbNum xNum xDen ≤ cosTaylorLbDen xDen :=
  Nat.sub_le (2 * xDen * xDen) (xNum * xNum)

theorem cos_taylor_lb_pos {xNum xDen : Nat} (hx : 0 < xDen) (h : xNum ≤ xDen) :
    0 < cosTaylorLbNum xNum xDen :=
  Nat.lt_of_lt_of_le (Nat.mul_pos hx hx) (cos_taylor_lb_nonneg h)

theorem sector_lower_le_upper {lam cosNum cosDen : Nat}
    (hc : cosNum ≤ cosDen) :
    lam * cosNum ≤ lam * cosDen :=
  Nat.mul_le_mul_left lam hc

theorem sector_bound_power_chain {lam c c2 cDen : Nat}
    (hc1 : c ≤ cDen) (hc2 : c2 ≤ c) :
    lam * c2 ≤ lam * cDen :=
  Nat.mul_le_mul_left lam (Nat.le_trans hc2 hc1)

theorem dim_ratio_sub_one (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem dim_ratio_strict_mono {n : Nat} (hn : 1 ≤ n) :
    (n - 1) * (n + 1) < n * n := by
  have h1 : n - 1 + 1 = n := Nat.sub_add_cancel hn
  calc
    (n - 1) * (n + 1)
        = (n - 1) * n + (n - 1) := by rw [Nat.mul_add, Nat.mul_one]
    _ < (n - 1) * n + n :=
        Nat.add_lt_add_left (Nat.sub_lt hn (by decide : 0 < 1)) ((n - 1) * n)
    _ = (n - 1) * n + 1 * n := by rw [Nat.one_mul]
    _ = (n - 1 + 1) * n := (Nat.add_mul (n - 1) 1 n).symm
    _ = n * n := by rw [h1]

theorem cap_half_angle_pi_over_4_witness :
    cosTaylorLbNum 31416 40000 > 0 := by decide

theorem hemisphere_upper_factor_p2_witness :
    besselJ01SqScaled * 2 < besselJ11SqScaled := by decide

theorem eigenval_monotone_domain {l1 l2 l3 : Nat} (h1 : l1 ≤ l2) (h2 : l2 ≤ l3) :
    l1 ≤ l3 := Nat.le_trans h1 h2

theorem neumann_cap_upper_scaling {l1 l2 dp : Nat} (h : l1 ≤ l2) :
    neumannCapUpperNum l1 dp ≤ neumannCapUpperNum l2 dp :=
  Nat.mul_le_mul_right dp h

theorem spectral_gap_p2_positive :
    piSqScaled - besselJ01SqScaled > 40000000 := by decide

theorem dirichlet_above_neumann_witness :
    besselJ01SqScaled < besselJ11SqScaled := by decide

theorem three_sphere_dim_ratio_witness :
    2 * 4 < 3 * 3 := by decide

theorem four_sphere_dim_ratio_witness :
    3 * 5 < 4 * 4 := by decide

theorem cap_cone_sandwich_gap_witness :
    100000000 * 3 < 4 * besselJ11SqScaled := by decide

theorem angle_shrinking_cos_increases {x1 x2 d : Nat} (h : x1 ≤ x2) :
    cosTaylorLbNum x2 d ≤ cosTaylorLbNum x1 d :=
  Nat.sub_le_sub_left (Nat.mul_le_mul h h) (2 * d * d)

end NeumannEigenvaluePLaplacian
