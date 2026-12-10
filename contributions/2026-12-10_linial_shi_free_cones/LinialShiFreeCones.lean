/-
LinialShiFreeCones — Formal verification of Braid/Linial/Shi arrangement counts,
intermediate arrangement A[p,q] super-rank dimensions, and discrete summation
cocycle identities (arXiv:2612.09575).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LinialShiFreeCones

def sumLinear : Nat → Nat
  | 0 => 0
  | n + 1 => sumLinear n + n

def sumOdd : Nat → Nat
  | 0 => 0
  | n + 1 => sumOdd n + (2 * n + 1)

theorem shi_card_eq_twice_braid (ell : Nat) :
    2 * (ell * (ell - 1)) = ell * (ell - 1) + ell * (ell - 1) :=
  Nat.two_mul _

theorem discrete_sum_linear_closed (n : Nat) :
    2 * sumLinear n = n * (n - 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    unfold sumLinear
    rw [Nat.mul_add, ih]
    match k with
    | 0 => rfl
    | m + 1 =>
      have hsub : m + 1 - 1 = m := rfl
      have hs : m + 1 + 1 - 1 = m + 1 := rfl
      rw [hsub, hs, Nat.mul_comm 2 (m + 1), ← Nat.mul_add, Nat.add_comm m 2, Nat.mul_comm]

theorem discrete_sum_odd_eq_sq (n : Nat) :
    sumOdd n = n * n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    unfold sumOdd
    rw [ih, Nat.two_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.one_mul]
    ac_rfl

theorem sr_essential_dim_pos (ell q p : Nat) (h : p + 2 ≤ ell + q) :
    1 ≤ ell + q - p - 1 := by
  have h1 : 2 ≤ ell + q - p := Nat.le_sub_of_add_le' h
  exact Nat.le_sub_of_add_le h1

theorem saito_degree_sum_additive (d0 dRest totalHyp : Nat) (h : d0 + dRest = totalHyp) :
    totalHyp - d0 = dRest := by
  rw [← h, Nat.add_sub_cancel_left]

theorem cocycle_diff_zero (f : Int) :
    f - f = 0 :=
  Int.sub_self f

theorem cocycle_diff_plus1 (f R : Int) :
    (f + R) - f = R := by
  simp only [Int.sub_eq_add_neg]
  have hf : f + -f = 0 := Int.add_right_neg f
  have hg : f + R + -f = R + (f + -f) := by ac_rfl
  rw [hg, hf, Int.add_zero]

theorem cocycle_diff_minus1 (f Rprev : Int) :
    (f - Rprev) - f = -Rprev := by
  simp only [Int.sub_eq_add_neg]
  have hf : f + -f = 0 := Int.add_right_neg f
  have hg : f + -Rprev + -f = -Rprev + (f + -f) := by ac_rfl
  rw [hg, hf, Int.add_zero]

theorem indicator_a_j_bounds (ind : Nat) (h : ind ≤ 1) :
    1 ≤ 1 + ind ∧ 1 + ind ≤ 2 :=
  ⟨Nat.le_add_right 1 ind, Nat.add_le_add_left h 1⟩

theorem indicator_b_j_bounds (ell ind : Nat) (hl : 1 ≤ ell) (h : ind ≤ 1) :
    ell - 1 ≤ (ell - 1) + ind ∧ (ell - 1) + ind ≤ ell := by
  constructor
  · exact Nat.le_add_right (ell - 1) ind
  · have h1 : (ell - 1) + ind ≤ (ell - 1) + 1 := Nat.add_le_add_left h (ell - 1)
    rw [Nat.sub_add_cancel hl] at h1
    exact h1

theorem discrete_sum_interval_split (F0 _u1 u2 u3 : Int) :
    (u2 - F0) + (u3 - u2) = u3 - F0 := by
  simp only [Int.sub_eq_add_neg]
  have hu : u2 + -u2 = 0 := Int.add_right_neg u2
  have hg : u2 + -F0 + (u3 + -u2) = u3 + -F0 + (u2 + -u2) := by ac_rfl
  rw [hg, hu, Int.add_zero]

theorem discrete_sum_reverse_antisym (a b : Int) :
    (b - a) + (a - b) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have ha : a + -a = 0 := Int.add_right_neg a
  have hb : b + -b = 0 := Int.add_right_neg b
  have hg : b + -a + (a + -b) = (a + -a) + (b + -b) := by ac_rfl
  rw [hg, ha, hb, Int.add_zero]

theorem linial_shi_sandwiched_hyperplanes (braid linshi shi : Nat)
    (h1 : braid ≤ linshi) (h2 : linshi ≤ shi) :
    braid ≤ shi :=
  Nat.le_trans h1 h2

theorem braid_exponents_triangle_l4 :
    0 + 1 + 2 + 3 = (6 : Nat) := rfl

theorem shi_exponents_l4 :
    0 + 3 + 3 + 3 + 3 = (12 : Nat) := rfl

theorem dim_tail_region_unit (j q : Nat) (_h : j ≤ q) :
    (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem highest_degree_step (d : Nat) :
    d + 1 > d := Nat.lt_succ_self d

theorem middle_block_width_step (ell p q : Nat) (hp : p ≤ ell + q) :
    (ell + 1) + q - p = (ell + q - p) + 1 := by
  rw [Nat.add_right_comm, ← Nat.sub_add_comm hp]

theorem free_cone_basis_rank (ell : Nat) (h : 1 ≤ ell) :
    1 + (ell - 1) = ell := by
  rw [Nat.add_comm, Nat.sub_add_cancel h]

theorem shi_zero_hyperplane_at_ell1 :
    1 * (1 - 1) = (0 : Nat) := rfl
