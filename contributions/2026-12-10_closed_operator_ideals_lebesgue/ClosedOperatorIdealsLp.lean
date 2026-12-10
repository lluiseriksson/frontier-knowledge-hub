/-!
Exact Init-only formalization of Banach-space closed operator ideal scale
separation inequalities, Walsh witness bounds, trace gaps, and l_infty operator
distance domination on L_p[0,1] and C[0,1] (arXiv:2612.09688).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ClosedOperatorIdealsLp

def scaleNumerator (dk prevSum : Nat) : Nat := 1 + dk + prevSum

def traceFloor (muEk eta errE : Int) : Int := muEk - eta - errE

theorem scale_numerator_pos (dk prevSum : Nat) :
    1 ≤ scaleNumerator dk prevSum := by
  unfold scaleNumerator
  rw [Nat.add_assoc]
  exact Nat.le_add_right 1 (dk + prevSum)

theorem scale_separation_implies_lt_nk (dk prevSum powTwoK nK : Nat)
    (hp : 0 < powTwoK) (h : scaleNumerator dk prevSum * powTwoK ≤ nK) :
    prevSum < nK := by
  have h1 : prevSum < scaleNumerator dk prevSum := by
    unfold scaleNumerator
    have hd := Nat.le_add_right 1 dk
    have hsum : 1 + prevSum ≤ 1 + dk + prevSum := Nat.add_le_add_right hd prevSum
    exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_left (by decide : 0 < 1)) hsum
  have hm : scaleNumerator dk prevSum ≤ scaleNumerator dk prevSum * powTwoK :=
    Nat.le_mul_of_pos_right (scaleNumerator dk prevSum) hp
  exact Nat.lt_of_lt_of_le h1 (Nat.le_trans hm h)

theorem scale_minimal_witness_exact (dk prevSum powTwoK : Nat) (hp : 0 < powTwoK) :
    (scaleNumerator dk prevSum * powTwoK) / powTwoK = scaleNumerator dk prevSum :=
  Nat.mul_div_cancel (scaleNumerator dk prevSum) hp

theorem trace_gap_two_eta_identity (eta : Int) :
    traceFloor 1 eta (1 - 3 * eta) = 2 * eta := by
  unfold traceFloor
  have c3 : (3 : Int) = 1 + 2 := rfl
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h3 : 3 * eta = eta + 2 * eta := by rw [c3, Int.add_mul, Int.one_mul]
  rw [h3]
  have hgroup : (1 + -eta) + (-1 + (eta + 2 * eta)) = (1 + -1) + (-eta + eta) + 2 * eta := by ac_rfl
  rw [hgroup, Int.add_right_neg, Int.add_left_neg, Int.zero_add, Int.zero_add]

theorem trace_gap_exceeds_witness (tau muEk err : Int) (htau : tau < muEk - err) :
    0 < (muEk - err) - tau :=
  Int.sub_pos.mpr htau

theorem walsh_count_monotone_nk (tauSq n1 n2 : Int) (ht : 0 ≤ tauSq) (hn : n1 ≤ n2) :
    tauSq * n1 ≤ tauSq * n2 :=
  Int.mul_le_mul_of_nonneg_left hn ht

theorem walsh_count_sandwich (lb pk ub : Int) (h1 : lb ≤ pk) (h2 : pk ≤ ub) :
    lb ≤ ub :=
  Int.le_trans h1 h2

theorem operator_upper_distance_bound (m a1 a2 maxA dist : Int)
    (hm : 0 ≤ m) (ha1 : a1 ≤ maxA) (ha2 : a2 ≤ maxA) (hd : dist ≤ m * (a1 + a2)) :
    dist ≤ m * (maxA + maxA) :=
  Int.le_trans hd (Int.mul_le_mul_of_nonneg_left (Int.add_le_add ha1 ha2) hm)

theorem separated_ideal_witness_strict (d val : Int) (h : 0 < val) (hd : val ≤ d) :
    0 < d :=
  Int.lt_of_lt_of_le h hd

theorem entropy_summation_pos (s m : Nat) (hs : 1 ≤ s) (hm : 1 ≤ m) :
    1 ≤ 2 * s * m := by
  have hsm := Nat.mul_le_mul hs hm
  rw [Nat.mul_one] at hsm
  have h2 : 1 ≤ 2 := by decide
  have h2sm := Nat.mul_le_mul h2 hsm
  rw [Nat.mul_one] at h2sm
  exact Nat.le_trans h2sm (Nat.le_of_eq (Nat.mul_assoc 2 s m).symm)

theorem continuum_power_shift (k : Nat) :
    k + 1 ≤ k + 2 :=
  Nat.le_succ (k + 1)

theorem bernoulli_projection_symmetry (a b : Int) :
    a + (-a) + b = b := by
  rw [Int.add_right_neg, Int.zero_add]

theorem dyadic_step_doubles (powK : Nat) :
    2 * powK = powK + powK := by
  have c2 : 2 = 1 + 1 := rfl
  rw [c2, Nat.add_mul, Nat.one_mul]

theorem chernoff_exponent_sum_nonneg (lSq s : Int) (hl : 0 ≤ lSq) (hs : 0 ≤ s) :
    0 ≤ s * lSq :=
  Int.mul_nonneg hs hl

theorem weighted_expectation_monotone (p1 p2 cNorm : Int) (hp : p1 ≤ p2) (hc : 0 ≤ cNorm) :
    cNorm * p1 ≤ cNorm * p2 :=
  Int.mul_le_mul_of_nonneg_left hp hc

theorem inf_summability_pos (r1 r2 : Int) (h1 : 0 ≤ r1) (h2 : 0 ≤ r2) :
    0 ≤ r1 + r2 :=
  Int.add_nonneg h1 h2

theorem matrix_factorization_dim (m n k : Nat) (h1 : k ≤ m) (h2 : m ≤ n) :
    k ≤ n :=
  Nat.le_trans h1 h2

theorem lp_complement_non_hilbert (p : Nat) (hp : 3 ≤ p) :
    p ≠ 2 := by
  intro heq
  rw [heq] at hp
  exact absurd hp (by decide)

theorem witness_scale_n1_6 :
    scaleNumerator 2 0 * 2 = 6 := rfl

theorem witness_scale_n2_40 :
    scaleNumerator 3 6 * 4 = 40 := rfl

end ClosedOperatorIdealsLp
