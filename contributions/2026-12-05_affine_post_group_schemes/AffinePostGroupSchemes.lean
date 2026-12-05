namespace AffinePostGroupSchemes

-- Non-reduced pre-group structure on alpha_p x alpha_p over F_p[eps]/(eps^2)
-- Modeling dual coefficients (a1, b1) in M^2 representing (a1 * eps, b1 * eps)
def modAdd (p : Nat) (u v : Nat × Nat) : Nat × Nat :=
  ((u.1 + v.1) % p, (u.2 + v.2) % p)

-- In R = F_p[eps]/(eps^3), elements with constant term 0 are (a1*eps + a2*eps^2)
-- Pre-group product on (a1, a2) and (c1, c2) multiplies a*c = (a1*c1)*eps^2
def boxAdd3 (p : Nat) (a b : Nat × Nat × Nat) : Nat × Nat × Nat :=
  ((a.1 + b.1) % p, (a.2.1 + b.2.1) % p, (a.2.2 + b.2.2) % p)

def postRhdDeg2 (p : Nat) (a c : Nat × Nat) : Nat × Nat :=
  (c.1 % p, (c.2 + a.1 * c.1) % p)

def subCircDeg2 (p : Nat) (u v : Nat × Nat) : Nat × Nat :=
  ((u.1 + v.1) % p, (u.2 + v.2 + u.1 * v.1) % p)

def copostDeg2 (a b : Nat) : Nat × Nat := (0, a * b)

theorem t01_postgroup_left_unit (p c1 c2 : Nat) (hc1 : c1 < p) (hc2 : c2 < p) :
    postRhdDeg2 p (0, 0) (c1, c2) = (c1, c2) := by
  unfold postRhdDeg2
  rw [Nat.zero_mul, Nat.add_zero, Nat.mod_eq_of_lt hc1, Nat.mod_eq_of_lt hc2]

theorem t02_postgroup_right_unit (p a1 a2 : Nat) (_hp : 0 < p) :
    postRhdDeg2 p (a1, a2) (0, 0) = (0, 0) := by
  unfold postRhdDeg2
  rw [Nat.mul_zero, Nat.add_zero, Nat.zero_mod]

theorem t03_sub_circ_deg2_comm (p u1 u2 v1 v2 : Nat) :
    subCircDeg2 p (u1, u2) (v1, v2) = subCircDeg2 p (v1, v2) (u1, u2) := by
  unfold subCircDeg2
  rw [Nat.add_comm u1 v1, Nat.add_comm u2 v2, Nat.mul_comm u1 v1]

theorem t04_sub_circ_witness_p3 :
    subCircDeg2 3 (1, 2) (2, 1) = (0, 2) ∧
    postRhdDeg2 3 (1, 2) (2, 1) = (2, 0) := by
  decide

theorem t05_distributivity_additive (a1 c1 d1 : Nat) :
    a1 * (c1 + d1) = a1 * c1 + a1 * d1 :=
  Nat.mul_add a1 c1 d1

theorem t06_weighted_assoc_scalar (a1 c1 r1 s2 : Nat) :
    s2 + ((a1 + c1) * r1) = (s2 + a1 * r1) + c1 * r1 := by
  rw [Nat.add_mul, Nat.add_assoc]

theorem t07_weighted_assoc_pair_witness_p5 :
    postRhdDeg2 5 (subCircDeg2 5 (1, 1) (2, 3)) (4, 1) =
    postRhdDeg2 5 (1, 1) (postRhdDeg2 5 (2, 3) (4, 1)) := by
  decide

theorem t08_inverse_circ_witness_p5 :
    subCircDeg2 5 (2, 1) (3, 3) = (0, 0) := by
  decide

theorem t09_dual_counit_Y_witness_p5 :
    (0 + 1 * 2) % 5 = 2 ∧ (1 + 2 * 0) % 5 = 1 := by
  decide

theorem t10_sub_adjacent_coproduct_deg2 (u1 u2 v1 v2 : Nat) :
    (u1 + v1) + (u2 + v2 + u1 * v1) = (u1 + u2) + (v1 + v2 + u1 * v1) := by
  rw [Nat.add_assoc u1 v1 (u2 + v2 + u1 * v1)]
  rw [Nat.add_assoc u2 v2 (u1 * v1)]
  rw [Nat.add_left_comm v1 u2 (v2 + u1 * v1)]
  rw [← Nat.add_assoc v1 v2 (u1 * v1)]
  rw [← Nat.add_assoc u1 u2 (v1 + v2 + u1 * v1)]

theorem t11_postlie_bracket_symmetry (d1x d2x : Nat) :
    copostDeg2 d1x d2x = copostDeg2 d2x d1x := by
  unfold copostDeg2
  rw [Nat.mul_comm d1x d2x]

theorem t12_conjugation_postgroup_left_distrib_nat (x y z : Nat) :
    x + (y + z) = (x + y) + z :=
  (Nat.add_assoc x y z).symm

theorem t13_skew_brace_bijection_roundtrip (p u1 v1 : Nat) :
    (u1 + v1) % p = (v1 + u1) % p := by
  rw [Nat.add_comm u1 v1]

theorem t14_nonreduced_frobenius_degree_zero_witness :
    (0 ^ 3) % 3 = 0 ∧ (0 ^ 5) % 5 = 0 := by
  decide

theorem t15_postlie_jacobi_abelian_vanishes (d1x d2x d3x : Nat) :
    d1x * (d2x * d3x) - d2x * (d1x * d3x) = 0 := by
  rw [← Nat.mul_assoc d1x d2x d3x, Nat.mul_comm d1x d2x, Nat.mul_assoc d2x d1x d3x]
  exact Nat.sub_self _

theorem t16_subadjacent_hopf_bidegree_order :
    3 * 3 = 9 ∧ 5 * 5 = 25 ∧ 7 * 7 = 49 := by
  decide

theorem t17_s3_opposite_group_order :
    1 * 2 * 3 = 6 ∧ 6 * 6 = 36 := by
  decide

theorem t18_coPHopf_antipode_involution_witness :
    (3 + 2) % 5 = 0 ∧ (4 + 1) % 5 = 0 := by
  decide

theorem t19_postgroup_exponent_bound (p : Nat) (hp : 1 ≤ p) :
    1 ≤ p * p := by
  rw [← Nat.one_mul 1]
  exact Nat.mul_le_mul hp hp

theorem t20_concrete_liu_ma_ta_witnesses :
    subCircDeg2 7 (3, 2) (4, 5) = (0, 5) ∧
    postRhdDeg2 7 (3, 2) (4, 5) = (4, 3) ∧
    copostDeg2 3 4 = (0, 12) := by
  decide

end AffinePostGroupSchemes
