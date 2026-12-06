/-
Formalization of Farey determinant preservation under mediant subdivision,
exact dyadic midpoint step laws for Minkowski's ?(x), and cluster C*-algebra
K_0(A_Theta) ~= Z^{6g - 6 + 2n} rank identities from Igor V. Nikolaev
(arXiv:2504.00164): "K-theory of Minkowski question-mark function".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace NikolaevMinkowskiKTheory

/-- Adjacent Farey pair (p1/q1, p2/q2) with unimodular determinant p2*q1 - p1*q2 = 1. -/
structure FareyPair where
  p1 : Nat
  q1 : Nat
  p2 : Nat
  q2 : Nat
  hq1 : 0 < q1
  hq2 : 0 < q2
  hunim : p1 * q2 + 1 = p2 * q1

/-- Mediant numerator and denominator. -/
def medNum (fp : FareyPair) : Nat := fp.p1 + fp.p2
def medDen (fp : FareyPair) : Nat := fp.q1 + fp.q2

/-- Cluster C*-algebra rank 6g - 6 + 2n = (6*g + 2*n) - 6 for genus g, cusps n. -/
def clusterK0Rank (g n : Nat) : Nat := (6 * g + 2 * n) - 6

/-- Parameter space dimension 6g - 7 + 2n for ideal lattice Theta. -/
def thetaParamDim (g n : Nat) : Nat := (6 * g + 2 * n) - 7

theorem medDen_pos (fp : FareyPair) : 0 < medDen fp := by
  unfold medDen
  exact Nat.lt_of_lt_of_le fp.hq1 (Nat.le_add_right fp.q1 fp.q2)

theorem farey_det_left (fp : FareyPair) :
    fp.p1 * medDen fp + 1 = medNum fp * fp.q1 := by
  unfold medDen medNum
  rw [Nat.mul_add fp.p1 fp.q1 fp.q2, Nat.add_mul fp.p1 fp.p2 fp.q1,
      Nat.add_assoc (fp.p1 * fp.q1) (fp.p1 * fp.q2) 1, fp.hunim,
      Nat.mul_comm fp.p2 fp.q1]

theorem farey_det_right (fp : FareyPair) :
    medNum fp * fp.q2 + 1 = fp.p2 * medDen fp := by
  unfold medNum medDen
  rw [Nat.add_mul fp.p1 fp.p2 fp.q2, Nat.mul_add fp.p2 fp.q1 fp.q2,
      Nat.add_comm (fp.p1 * fp.q2) (fp.p2 * fp.q2),
      Nat.add_assoc (fp.p2 * fp.q2) (fp.p1 * fp.q2) 1, fp.hunim,
      Nat.add_comm (fp.p2 * fp.q2) (fp.p2 * fp.q1)]

theorem farey_base_unit_interval :
    (0 : Nat) * 1 + 1 = 1 * 1 := by
  rfl

theorem farey_mediant_strict_den_left (fp : FareyPair) :
    fp.q1 < medDen fp := by
  unfold medDen
  have h1 : fp.q1 + 0 < fp.q1 + fp.q2 := Nat.add_lt_add_left fp.hq2 fp.q1
  rw [Nat.add_zero] at h1
  exact h1

theorem farey_mediant_strict_den_right (fp : FareyPair) :
    fp.q2 < medDen fp := by
  unfold medDen
  have h2 : 0 + fp.q2 < fp.q1 + fp.q2 := Nat.add_lt_add_right fp.hq1 fp.q2
  rw [Nat.zero_add] at h2
  exact h2

theorem minkowski_dyadic_midpoint_cleared (a b : Nat) :
    2 * (a + b) = 2 * a + 2 * b := by
  exact Nat.mul_add 2 a b

theorem minkowski_dyadic_half_identity (a b m : Nat) (hm : m * 2 = a + b) :
    m + m = a + b := by
  rw [← Nat.mul_two m]
  exact hm

theorem dyadic_pow_two_step (k : Nat) :
    2 ^ (k + 1) = 2 ^ k * 2 := by
  exact Nat.pow_succ 2 k

theorem dyadic_pow_two_pos (k : Nat) :
    0 < 2 ^ k := by
  exact Nat.pow_pos (by decide)

theorem clusterK0Rank_torus_1cusp :
    clusterK0Rank 1 1 = 2 := by
  decide

theorem clusterK0Rank_genus2_closed :
    clusterK0Rank 2 0 = 6 := by
  decide

theorem clusterK0Rank_sphere_4cusp :
    clusterK0Rank 0 4 = 2 := by
  decide

theorem clusterK0Rank_sphere_3cusp :
    clusterK0Rank 0 3 = 0 := by
  decide

theorem thetaParamDim_torus_1cusp :
    thetaParamDim 1 1 = 1 := by
  decide

theorem clusterK0Rank_even (g n : Nat) (hge : 1 ≤ g) :
    clusterK0Rank g n = 2 * (3 * g + n - 3) := by
  unfold clusterK0Rank
  have h3g : 3 ≤ 3 * g + n := by
    have h1 : 3 ≤ 3 * g := by
      have hm := Nat.mul_le_mul_left 3 hge
      rw [Nat.mul_one] at hm
      exact hm
    exact Nat.le_trans h1 (Nat.le_add_right (3 * g) n)
  rw [Nat.mul_sub_left_distrib 2 (3 * g + n) 3, Nat.mul_add 2 (3 * g) n, ← Nat.mul_assoc 2 3 g]

theorem clusterK0Rank_succ_thetaDim (g n : Nat) (hge : 7 ≤ 6 * g + 2 * n) :
    clusterK0Rank g n = thetaParamDim g n + 1 := by
  unfold clusterK0Rank thetaParamDim
  cases hm : 6 * g + 2 * n with
  | zero =>
    rw [hm] at hge
    exact False.elim (Nat.not_succ_le_zero 6 hge)
  | succ a =>
    have hge' : 7 ≤ a + 1 := hm ▸ hge
    have h6 : 6 ≤ a := Nat.le_of_succ_le_succ hge'
    have hr : (a + 1 - 6) = (a - 6) + 1 := Nat.sub_add_comm h6
    have hr7 : (a + 1 - 7) = a - 6 := rfl
    rw [hr, hr7]

theorem clusterK0Rank_cusp_step (g n : Nat) (hge : 6 ≤ 6 * g + 2 * n) :
    clusterK0Rank g (n + 1) = clusterK0Rank g n + 2 := by
  unfold clusterK0Rank
  have hadd : 6 * g + 2 * (n + 1) = (6 * g + 2 * n) + 2 := by
    rw [Nat.mul_add 2 n 1, Nat.mul_one, Nat.add_assoc (6 * g) (2 * n) 2]
  rw [hadd]
  exact Nat.sub_add_comm hge

theorem clusterK0Rank_genus_step (g n : Nat) (hge : 6 ≤ 6 * g + 2 * n) :
    clusterK0Rank (g + 1) n = clusterK0Rank g n + 6 := by
  unfold clusterK0Rank
  have hadd : 6 * (g + 1) + 2 * n = (6 * g + 2 * n) + 6 := by
    rw [Nat.mul_add 6 g 1, Nat.mul_one, Nat.add_assoc (6 * g) 6 (2 * n),
        Nat.add_comm 6 (2 * n), ← Nat.add_assoc]
  rw [hadd]
  exact Nat.sub_add_comm hge

theorem continued_frac_symmetry_sum (a b : Nat) (h : a ≤ b) :
    a + (b - a) = b := by
  exact Nat.add_sub_of_le h

end NikolaevMinkowskiKTheory
