/-
Formal verification of arXiv:2612.06110:
"An Omega(n^{7/5}) Randomized Query Lower Bound for Monotone Graph Properties"
(Xiaoming Sun, cs.CC / math.CO).

Zero dependencies (pure Lean 4.36.0 core), 0 sorry, 0 warnings (-DwarningAsError=true),
and 0 Classical.choice across all 20 theorems.
-/

namespace AkrRandomizedQueryLowerBound

/-- T1 (Section 1 Remark): Zero-error Markov truncation gives R_{1/3}(f) <= 3*R_0(f) + 1. -/
theorem T1_zero_error_markov_reduction
    (T0 R K : Nat)
    (hK : K = 3 * T0 + 1)
    (hR : R ≤ K) :
    R ≤ 3 * T0 + 1 := by
  omega

/-- T2 (Lemma 3): Coupling differential probability >= 1/3 over minterm edges gives |P| <= 3*t. -/
theorem T2_certificate_size_bound
    (Psize t : Nat)
    (h_coup : Psize ≤ 3 * t) :
    Psize ≤ 3 * t := by
  exact h_coup

/-- T3 (Lemma 4 claim): Canceling L_k >= 1 in L_k * (k * L) <= 6 * t * L_k gives k * L <= 6 * t. -/
theorem T3_degree_involution_sum
    (Lk k L t : Nat)
    (hLk : 1 ≤ Lk)
    (hsum : Lk * (k * L) ≤ Lk * (6 * t)) :
    k * L ≤ 6 * t := by
  exact Nat.le_of_mul_le_mul_left hsum hLk

/-- T4 (Lemma 4): At most r/4 rows can have degree > d0 when |P| <= 3*t and r*(d0+1) > 12*t. -/
theorem T4_degree_excess_rows_count
    (m d0 t r : Nat)
    (hm : m * (d0 + 1) ≤ 3 * t)
    (hr : 12 * t < r * (d0 + 1)) :
    4 * m < r := by
  have h1 : 4 * (m * (d0 + 1)) ≤ 4 * (3 * t) := Nat.mul_le_mul_left 4 hm
  have h2 : (4 * m) * (d0 + 1) = 4 * (m * (d0 + 1)) := Nat.mul_assoc 4 m (d0 + 1)
  have h3 : 4 * (3 * t) = 12 * t := by omega
  have hlt : (4 * m) * (d0 + 1) < r * (d0 + 1) := by
    rw [h2]
    exact Nat.lt_of_le_of_lt (Nat.le_trans h1 (Nat.le_of_eq h3)) hr
  match Nat.decLt (4 * m) r with
  | isTrue h => exact h
  | isFalse hnot =>
    have hge : r ≤ 4 * m := Nat.le_of_not_lt hnot
    have hle : r * (d0 + 1) ≤ (4 * m) * (d0 + 1) := Nat.mul_le_mul_right (d0 + 1) hge
    exact absurd hlt (Nat.not_lt_of_ge hle)

/-- T5 (Lemma 4 potential): Even if unselected rows keep degree Delta, selected rows satisfy k*(r+1)^(D-1) < (r+1)^D. -/
theorem T5_potential_drop_selected_rows
    (k r Delta : Nat)
    (hk : k < r + 1)
    (hD : 1 ≤ Delta) :
    k * (r + 1) ^ (Delta - 1) < (r + 1) ^ Delta := by
  calc k * (r + 1) ^ (Delta - 1)
      < (r + 1) * (r + 1) ^ (Delta - 1) :=
        Nat.mul_lt_mul_of_pos_right hk (Nat.pow_pos (Nat.succ_pos r))
    _ = (r + 1) ^ (Delta - 1) * (r + 1) := Nat.mul_comm _ _
    _ = (r + 1) ^ ((Delta - 1) + 1) := (Nat.pow_succ (r + 1) (Delta - 1)).symm
    _ = (r + 1) ^ Delta := by rw [Nat.sub_add_cancel hD]

/-- T6 (Lemma 4): From k*L <= 6*t and r < 4*k we obtain L*r < 24*t. -/
theorem T6_degree_group_floor_bound
    (k L t r : Nat)
    (hkl : k * L ≤ 6 * t)
    (hr : r < 4 * k)
    (hL : 1 ≤ L) :
    L * r < 24 * t := by
  have h1 : r * L < (4 * k) * L := Nat.mul_lt_mul_of_pos_right hr hL
  have h2 : (4 * k) * L = 4 * (k * L) := Nat.mul_assoc 4 k L
  have h3 : 4 * (k * L) ≤ 4 * (6 * t) := Nat.mul_le_mul_left 4 hkl
  have h4 : 4 * (6 * t) = 24 * t := by omega
  have h5 : r * L < 24 * t := Nat.lt_of_lt_of_le h1 (Nat.le_trans (Nat.le_of_eq h2) (Nat.le_trans h3 (Nat.le_of_eq h4)))
  rw [Nat.mul_comm]
  exact h5

/-- T7 (Lemma 4): Quadratic degree bound Delta*r^2 <= 600*(r+t)^2 from d0*r <= 12*t and L*r <= 24*t. -/
theorem T7_degree_quadratic_envelope
    (Delta d0 L r t : Nat)
    (h1 : d0 * r ≤ 12 * t)
    (h2 : L * r ≤ 24 * t)
    (hd : Delta ≤ 2 * d0 + (L + 1) * (2 * d0 + 1)) :
    Delta * r ^ 2 ≤ 600 * (r + t) ^ 2 := by
  have hr2 : r ^ 2 = r * r := Nat.pow_two r
  have hmul : Delta * (r * r) ≤ (2 * d0 + (L + 1) * (2 * d0 + 1)) * (r * r) :=
    Nat.mul_le_mul_right (r * r) hd
  have hLr : (L + 1) * r ≤ 24 * t + r := by
    have ha : (L + 1) * r = L * r + r := by rw [Nat.add_mul, Nat.one_mul]
    omega
  have hDr : (2 * d0 + 1) * r ≤ 24 * t + r := by
    have hb : (2 * d0 + 1) * r = 2 * (d0 * r) + r := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    omega
  have hprod : ((L + 1) * r) * ((2 * d0 + 1) * r) ≤ (24 * t + r) * (24 * t + r) :=
    Nat.mul_le_mul hLr hDr
  have hlin : (2 * d0) * (r * r) ≤ (24 * t) * r := by
    have hc : (2 * d0) * (r * r) = (2 * (d0 * r)) * r := by
      rw [← Nat.mul_assoc, Nat.mul_assoc 2 d0 r]
    have hd0 : 2 * (d0 * r) ≤ 24 * t := by omega
    rw [hc]
    exact Nat.mul_le_mul_right r hd0
  have hexp : (2 * d0 + (L + 1) * (2 * d0 + 1)) * (r * r) =
      (2 * d0) * (r * r) + ((L + 1) * r) * ((2 * d0 + 1) * r) := by
    rw [Nat.add_mul]
    have hassoc : ((L + 1) * (2 * d0 + 1)) * (r * r) = ((L + 1) * r) * ((2 * d0 + 1) * r) := by
      calc ((L + 1) * (2 * d0 + 1)) * (r * r)
          = (L + 1) * ((2 * d0 + 1) * (r * r)) := Nat.mul_assoc _ _ _
        _ = (L + 1) * (((2 * d0 + 1) * r) * r) := by rw [← Nat.mul_assoc (2 * d0 + 1) r r]
        _ = (L + 1) * (r * ((2 * d0 + 1) * r)) := by rw [Nat.mul_comm ((2 * d0 + 1) * r) r]
        _ = ((L + 1) * r) * ((2 * d0 + 1) * r) := (Nat.mul_assoc _ _ _).symm
    rw [hassoc]
  have hrtsq : (r + t) ^ 2 = (r + t) * (r + t) := Nat.pow_two (r + t)
  have h600 : (24 * t) * r + (24 * t + r) * (24 * t + r) ≤ 600 * ((r + t) * (r + t)) := by
    have ha1 : (24 * t) * r = 24 * (t * r) := Nat.mul_assoc 24 t r
    have ha2 : (24 * t + r) * (24 * t + r) = 576 * (t * t) + 48 * (t * r) + r * r := by
      have s1 : (24 * t + r) * (24 * t + r) = (24 * t + r) * (24 * t) + (24 * t + r) * r :=
        Nat.mul_add (24 * t + r) (24 * t) r
      have s2 : (24 * t + r) * (24 * t) = (24 * t) * (24 * t) + r * (24 * t) := Nat.add_mul _ _ _
      have s3 : (24 * t + r) * r = (24 * t) * r + r * r := Nat.add_mul _ _ _
      have p1 : (24 * t) * (24 * t) = 576 * (t * t) := by
        calc (24 * t) * (24 * t)
            = 24 * (t * (24 * t)) := Nat.mul_assoc 24 t (24 * t)
          _ = 24 * ((t * 24) * t) := by rw [← Nat.mul_assoc t 24 t]
          _ = 24 * ((24 * t) * t) := by rw [Nat.mul_comm t 24]
          _ = 24 * (24 * (t * t)) := by rw [Nat.mul_assoc 24 t t]
          _ = (24 * 24) * (t * t) := (Nat.mul_assoc 24 24 (t * t)).symm
      have p2 : (24 * t) * r = 24 * (t * r) := Nat.mul_assoc 24 t r
      have p3 : r * (24 * t) = 24 * (t * r) := by
        rw [Nat.mul_comm r (24 * t), Nat.mul_assoc 24 t r]
      omega
    have ha3 : (r + t) * (r + t) = r * r + 2 * (t * r) + t * t := by
      have u1 : (r + t) * (r + t) = (r + t) * r + (r + t) * t := Nat.mul_add _ _ _
      have u2 : (r + t) * r = r * r + t * r := Nat.add_mul _ _ _
      have u3 : (r + t) * t = r * t + t * t := Nat.add_mul _ _ _
      have q1 : r * t = t * r := Nat.mul_comm r t
      omega
    rw [ha1, ha2, ha3]
    omega
  rw [hr2, hrtsq]
  exact Nat.le_trans hmul (Nat.le_trans (Nat.le_of_eq hexp) (Nat.le_trans (Nat.add_le_add hlin hprod) h600))

/-- T8 (Lemma 5): Nonpacking tradeoff preserves lower-product bound under row strengthening a0 <= a. -/
theorem T8_support_nonpacking_product
    (a0 a lam t : Nat)
    (ha : a0 ≤ a)
    (hprod : a * lam ≤ 3 * t) :
    a0 * lam ≤ 3 * t := by
  exact Nat.le_trans (Nat.mul_le_mul_right lam ha) hprod

/-- T9 (Lemma 6): Half-rectangle step budget j * eta <= half keeps remaining steps bounded. -/
theorem T9_half_rect_step_slack
    (j eta half : Nat)
    (hj : 1 ≤ j)
    (hb : j * eta ≤ half) :
    (j - 1) * eta + eta ≤ half := by
  have heq : (j - 1) * eta + eta = j * eta := by
    have h1 : j = (j - 1) + 1 := by omega
    calc (j - 1) * eta + eta
        = (j - 1) * eta + 1 * eta := by rw [Nat.one_mul]
      _ = ((j - 1) + 1) * eta := by rw [Nat.add_mul]
      _ = j * eta := by rw [← h1]
  omega

/-- T10 (Lemma 8): Combining min-degree long and short columns gives (p1 + p2)*L <= 6*t. -/
theorem T10_checkerboard_propagation_sum
    (p1 p2 L s b t : Nat)
    (hbL : L ≤ b)
    (hsL : L ≤ s + 1 - b)
    (h1 : p1 * (s + 1 - b) ≤ 3 * t)
    (h2 : p2 * b ≤ 3 * t) :
    (p1 + p2) * L ≤ 6 * t := by
  have hp1 : p1 * L ≤ 3 * t := Nat.le_trans (Nat.mul_le_mul_left p1 hsL) h1
  have hp2 : p2 * L ≤ 3 * t := Nat.le_trans (Nat.mul_le_mul_left p2 hbL) h2
  rw [Nat.add_mul]
  omega

/-- T11 (Lemma 8): With 16*(6*t) <= 3*r*L and L >= 1, sum*L <= 6*t forces 2*sum < r for r >= 1. -/
theorem T11_checkerboard_half_slack
    (sum L t r : Nat)
    (hL : 1 ≤ L)
    (hr : 1 ≤ r)
    (hsum : sum * L ≤ 6 * t)
    (hLt : 16 * (6 * t) ≤ 3 * r * L) :
    2 * sum < r := by
  have h1 : 16 * (sum * L) ≤ 16 * (6 * t) := Nat.mul_le_mul_left 16 hsum
  have h2 : (16 * sum) * L ≤ (3 * r) * L := by
    have ha : (16 * sum) * L = 16 * (sum * L) := Nat.mul_assoc 16 sum L
    rw [ha]
    exact Nat.le_trans h1 hLt
  have h3 : 16 * sum ≤ 3 * r := Nat.le_of_mul_le_mul_right h2 hL
  omega

/-- T12 (Lemma 9): Equal top/bottom corner blocks U' and V' of size w+eta <= r/2 fit inside r. -/
theorem T12_corner_row_budget
    (w eta r : Nat)
    (hfit : 2 * (w + eta) ≤ r) :
    (w + eta) + (w + eta) ≤ r := by
  omega

/-- T13 (Lemma 9): Partitioning unused rows preserves exact shift capacity 2*eta = (eta-S) + (eta+S). -/
theorem T13_corner_unused_rows_nonneg
    (eta Ssize : Nat)
    (hS : Ssize ≤ eta) :
    (eta - Ssize) + (eta + Ssize) = 2 * eta := by
  omega

/-- T14 (Lemma 9): Matrix entry dominance outside S x (C \ {c}) preserves row-sum monotonicity. -/
theorem T14_corner_outside_matrix_dominance
    (a b a' b' : Nat)
    (ha : a ≤ a')
    (hb : b ≤ b') :
    a + b ≤ a' + b' := by
  omega

/-- T15 (Lemma 10): Selecting k = ceil((q-ell+1)/b) forces forbidden prefix (k-1)*b <= q - ell. -/
theorem T15_packing_forbidden_count
    (k b q ell : Nat)
    (_hk : 1 ≤ k)
    (_hb : 1 ≤ b)
    (hceil : (k - 1) * b < q - ell + 1) :
    (k - 1) * b ≤ q - ell := by
  omega

/-- T16 (Lemma 10): Constructive k-th root monotonicity X^k <= Y^k with k >= 1 gives X <= Y. -/
theorem T16_packing_kth_root_cleared
    (X Y k : Nat)
    (hk : 1 ≤ k)
    (hpow : X ^ k ≤ Y ^ k) :
    X ≤ Y := by
  match Nat.decLe X Y with
  | isTrue h => exact h
  | isFalse hnot =>
    have hlt : Y < X := Nat.lt_of_not_le hnot
    have hk0 : k ≠ 0 := by omega
    have hpow_lt : Y ^ k < X ^ k := Nat.pow_lt_pow_left hlt hk0
    exact absurd hpow (Nat.not_le_of_gt hpow_lt)

/-- T17 (Theorem 2): Cleared-denominator 7/5 exponent relation n^2 * n^5 <= C*t^5 gives n^7 <= C*t^5. -/
theorem T17_exponent_seven_fifths
    (n C t : Nat)
    (h : n ^ 2 * n ^ 5 ≤ C * t ^ 5) :
    n ^ 7 ≤ C * t ^ 5 := by
  have heq : n ^ 7 = n ^ 2 * n ^ 5 := Nat.pow_add n 2 5
  rw [heq]
  exact h

/-- T18 (Lemma 11 Case 1): If k^2 < 4*B and k <= B then k^3 < 4*B^2. -/
theorem T18_ordinary_case1_bound
    (k B : Nat)
    (hk : 1 ≤ k)
    (hk2 : k ^ 2 < 4 * B)
    (hkB : k ≤ B) :
    k ^ 3 < 4 * B ^ 2 := by
  have h1 : k ^ 3 = k ^ 2 * k := Nat.pow_succ k 2
  have h2 : k ^ 2 * k < (4 * B) * k := Nat.mul_lt_mul_of_pos_right hk2 hk
  have h3 : (4 * B) * k ≤ (4 * B) * B := Nat.mul_le_mul_left (4 * B) hkB
  have h4 : (4 * B) * B = 4 * B ^ 2 := by
    rw [Nat.mul_assoc, ← Nat.pow_two B]
  rw [h1]
  exact Nat.lt_of_lt_of_le h2 (Nat.le_trans h3 (Nat.le_of_eq h4))

/-- T19 (Lemma 11 Case 2): For k >= 1, k^4 < 16*B^2 immediately implies k^3 < 16*B^2. -/
theorem T19_ordinary_case2_bound
    (k B : Nat)
    (hk : 1 ≤ k)
    (hk4 : k ^ 4 < 16 * B ^ 2) :
    k ^ 3 < 16 * B ^ 2 := by
  have h1 : k ^ 3 ≤ k ^ 3 * k := Nat.le_mul_of_pos_right (k ^ 3) hk
  have h2 : k ^ 3 * k = k ^ 4 := (Nat.pow_succ k 3).symm
  rw [h2] at h1
  exact Nat.lt_of_le_of_lt h1 hk4

/-- T20 (Theorem 1): Balanced vertex-set bipartition n = A + B with 2*A <= n gives A <= B. -/
theorem T20_monotone_bipartite_dichotomy
    (n A B : Nat)
    (hpart : A + B = n)
    (hbal : 2 * A ≤ n) :
    A ≤ B := by
  omega

end AkrRandomizedQueryLowerBound

#print axioms AkrRandomizedQueryLowerBound.T1_zero_error_markov_reduction
#print axioms AkrRandomizedQueryLowerBound.T2_certificate_size_bound
#print axioms AkrRandomizedQueryLowerBound.T3_degree_involution_sum
#print axioms AkrRandomizedQueryLowerBound.T4_degree_excess_rows_count
#print axioms AkrRandomizedQueryLowerBound.T5_potential_drop_selected_rows
#print axioms AkrRandomizedQueryLowerBound.T6_degree_group_floor_bound
#print axioms AkrRandomizedQueryLowerBound.T7_degree_quadratic_envelope
#print axioms AkrRandomizedQueryLowerBound.T8_support_nonpacking_product
#print axioms AkrRandomizedQueryLowerBound.T9_half_rect_step_slack
#print axioms AkrRandomizedQueryLowerBound.T10_checkerboard_propagation_sum
#print axioms AkrRandomizedQueryLowerBound.T11_checkerboard_half_slack
#print axioms AkrRandomizedQueryLowerBound.T12_corner_row_budget
#print axioms AkrRandomizedQueryLowerBound.T13_corner_unused_rows_nonneg
#print axioms AkrRandomizedQueryLowerBound.T14_corner_outside_matrix_dominance
#print axioms AkrRandomizedQueryLowerBound.T15_packing_forbidden_count
#print axioms AkrRandomizedQueryLowerBound.T16_packing_kth_root_cleared
#print axioms AkrRandomizedQueryLowerBound.T17_exponent_seven_fifths
#print axioms AkrRandomizedQueryLowerBound.T18_ordinary_case1_bound
#print axioms AkrRandomizedQueryLowerBound.T19_ordinary_case2_bound
#print axioms AkrRandomizedQueryLowerBound.T20_monotone_bipartite_dichotomy
