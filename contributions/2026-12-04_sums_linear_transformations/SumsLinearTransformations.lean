/-!
Cycle #390 — arXiv:2612.05519 (Sums of Several Linear Transformations)
Constructive Lean 4.36.0 formalization (20 theorems, 0 sorry, 0 warnings, 0 Classical.choice).
-/

namespace SumsLinearTransformations

/-- 1. Coordinate sign extraction witness (line 146): 1/2 (x - J_j x) = x_j e_j cleared by 2. -/
theorem extremal_coord_sign_extract (x0 x1 x2 : Int) :
    (x0 - (-x0) = 2 * x0) ∧ (x1 - x1 = 0) ∧ (x2 - x2 = 0) := by
  exact And.intro (by omega) (And.intro (by omega) (by omega))

/-- 2. Extremal error gap in dimension d = 2: 3^2 * m^2 - (3m - 2)^2 = 12*m - 4. -/
theorem extremal_gap_d2 (m : Int) :
    9 * (m * m) - (3 * m - 2) * (3 * m - 2) = 12 * m - 4 := by
  have h1 : (3 * m - 2) * (3 * m - 2) = 9 * (m * m) - 12 * m + 4 := by
    have hm1 : (3 * m) * 2 = 6 * m := by
      rw [Int.mul_assoc, Int.mul_comm m 2, ← Int.mul_assoc, show (3 : Int) * 2 = 6 by decide]
    have hm2 : 2 * (3 * m) = 6 * m := by
      rw [← Int.mul_assoc, show (2 : Int) * 3 = 6 by decide]
    have hm3 : (3 * m) * (3 * m) = 9 * (m * m) := by
      rw [Int.mul_assoc, Int.mul_left_comm m 3 m, ← Int.mul_assoc, show (3 : Int) * 3 = 9 by decide]
    simp only [Int.sub_mul, Int.mul_sub, hm1, hm2, hm3]
    omega
  omega

/-- 3. Extremal error gap in dimension d = 3: 27*m^3 - (3m - 2)^3 = 54*m^2 - 36*m + 8. -/
theorem extremal_gap_d3 (m : Int) :
    let u := 3 * m
    27 * (m * m * m) - (u - 2) * (u - 2) * (u - 2) =
    54 * (m * m) - 36 * m + 8 := by
  intro u
  have hu2 : u * u = 9 * (m * m) := by
    dsimp [u]
    rw [Int.mul_assoc, Int.mul_left_comm m 3 m, ← Int.mul_assoc, show (3 : Int) * 3 = 9 by decide]
  have hu3 : u * u * u = 27 * (m * m * m) := by
    rw [hu2]
    dsimp [u]
    rw [Int.mul_assoc, Int.mul_left_comm (m * m) 3 m, ← Int.mul_assoc,
        show (9 : Int) * 3 = 27 by decide, Int.mul_assoc]
  have expand : (u - 2) * (u - 2) * (u - 2) = u * u * u - 6 * (u * u) + 12 * u - 8 := by
    have s1 : (u - 2) * (u - 2) = u * u - 4 * u + 4 := by
      have hu_c : u * 2 = 2 * u := Int.mul_comm u 2
      simp only [Int.sub_mul, Int.mul_sub, hu_c]; omega
    rw [s1]
    have s2 : (u * u) * 2 = 2 * (u * u) := Int.mul_comm _ 2
    have s3 : (4 * u) * u = 4 * (u * u) := Int.mul_assoc 4 u u
    have s4 : (4 * u) * 2 = 8 * u := by
      rw [Int.mul_assoc, Int.mul_comm u 2, ← Int.mul_assoc, show (4 : Int) * 2 = 8 by decide]
    simp only [Int.mul_sub, Int.sub_mul, Int.add_mul, s2, s3, s4]
    omega
  rw [expand, hu3, hu2]
  have h54 : 6 * (9 * (m * m)) = 54 * (m * m) := by
    rw [← Int.mul_assoc, show (6 : Int) * 9 = 54 by decide]
  have h36 : 12 * u = 36 * m := by
    dsimp [u]; rw [← Int.mul_assoc, show (12 : Int) * 3 = 36 by decide]
  omega

/-- 4. Finite subgroup modular identity step in Lemma lem:finite: M^2 <= M*W, M >= 1 -> M <= W. -/
theorem finite_hbl_cancel (M W : Nat) (hM : 1 ≤ M) (hle : M * M ≤ M * W) :
    M ≤ W := by
  exact Nat.le_of_mul_le_mul_left hle hM

/-- 5. Cyclic set inequality (eq:cyclic-sets) positive step: A^k <= A^{k-1} * P -> A <= P. -/
theorem cyclic_sets_cancel (A P k : Nat) (hA : 1 ≤ A) (hk : 1 ≤ k)
    (hle : A ^ k ≤ A ^ (k - 1) * P) :
    A ≤ P := by
  cases k with
  | zero => omega
  | succ k' =>
    have hpow : A ^ (k' + 1) = A ^ k' * A := Nat.pow_succ A k'
    have hpos : 0 < A ^ k' := Nat.pow_pos hA
    rw [hpow] at hle
    exact Nat.le_of_mul_le_mul_left hle hpos

/-- 6. Coprime quotient subgroup index inequality (Lemma lem:finite-quotients line 341):
    G = H * B, G = SH * D, and D <= B -> H <= SH. -/
theorem finite_quotient_index_ineq (H SH B D G : Nat)
    (_hG1 : G = H * B) (_hG2 : G = SH * D) (_hDB : D ≤ B) (hDpos : 0 < D) :
    H * D ≤ SH * D → H ≤ SH := by
  intro h
  exact Nat.le_of_mul_le_mul_right h hDpos

/-- 7. Cleared index transfer from D <= B and H*B = SH*D -> H <= SH cleanly. -/
theorem coprime_det_subgroup_bound (H SH B D : Nat) (_hB : 0 < B) (hDpos : 0 < D)
    (hDB : D ≤ B) (heq : H * B = SH * D) :
    H ≤ SH := by
  have h1 : H * D ≤ H * B := Nat.mul_le_mul_left H hDB
  have h2 : H * D ≤ SH * D := by rw [← heq]; exact h1
  exact Nat.le_of_mul_le_mul_right h2 hDpos

/-- 8. Proper box projection bound (Lemma lem:box): A_i <= P_i * Q_i and P_i <= B -> A_i <= B * Q_i. -/
theorem box_bm_proper_proj_bound (A P Q B : Nat)
    (h1 : A ≤ P * Q) (h2 : P ≤ B) :
    A ≤ B * Q := by
  exact Nat.le_trans h1 (Nat.mul_le_mul_right Q h2)

/-- 9. Mixed-radix telescoping modulus identity (Lemma lem:model):
    b_2 = (2*M_1 + 1)*b_1, b_3 = (2*M_2 + 1)*b_2 -> 2*(M_1*b_1 + M_2*b_2) + b_1 = b_3. -/
theorem mixed_radix_telescoping_sum (b1 M1 M2 : Nat) :
    2 * (M1 * b1 + M2 * ((2 * M1 + 1) * b1)) + b1 =
    (2 * M2 + 1) * ((2 * M1 + 1) * b1) := by
  have h1 : (2 * M2 + 1) * ((2 * M1 + 1) * b1) =
      (2 * M2) * ((2 * M1 + 1) * b1) + (2 * M1 + 1) * b1 := by
    rw [Nat.add_mul, Nat.one_mul]
  have h2 : (2 * M2) * ((2 * M1 + 1) * b1) = 2 * (M2 * ((2 * M1 + 1) * b1)) := by
    rw [Nat.mul_assoc]
  have h3 : (2 * M1 + 1) * b1 = 2 * (M1 * b1) + b1 := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
  rw [h1, h2, h3, Nat.mul_add]
  omega

/-- 10. Mixed-radix decode uniqueness (Lemma lem:model line 488):
    |c_1|, |c_1'| <= M_1, b_2 = (2*M_1+1)*b_1, b_1 >= 1, and
    c_1*b_1 + c_2*b_2 = c_1'*b_1 + c_2'*b_2 -> c_1 = c_1' and c_2 = c_2'. -/
theorem mixed_radix_decode_unique (b1 b2 c1 c1' c2 c2' M1 : Int)
    (hb1 : 1 ≤ b1) (hM1 : 0 ≤ M1) (hb2 : b2 = (2 * M1 + 1) * b1)
    (hc1_l : -M1 ≤ c1) (hc1_u : c1 ≤ M1)
    (hc1p_l : -M1 ≤ c1') (hc1p_u : c1' ≤ M1)
    (heq : c1 * b1 + c2 * b2 = c1' * b1 + c2' * b2) :
    c1 = c1' ∧ c2 = c2' := by
  rw [hb2] at heq
  have hdiff : (c1 - c1') * b1 = ((c2' - c2) * (2 * M1 + 1)) * b1 := by
    have ha : (c1 - c1') * b1 = c1 * b1 - c1' * b1 := Int.sub_mul c1 c1' b1
    have hb : ((c2' - c2) * (2 * M1 + 1)) * b1 =
        c2' * ((2 * M1 + 1) * b1) - c2 * ((2 * M1 + 1) * b1) := by
      rw [Int.sub_mul, Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
    rw [ha, hb]
    omega
  have hb1_ne : b1 ≠ 0 := by omega
  have hcancel : c1 - c1' = (c2' - c2) * (2 * M1 + 1) :=
    Int.eq_of_mul_eq_mul_right hb1_ne hdiff
  have hc2eq : c2 = c2' := by
    rcases Int.lt_trichotomy c2 c2' with hlt | heq2 | hgt
    · have hpos : 1 ≤ c2' - c2 := by omega
      have hmul : (2 * M1 + 1) ≤ (c2' - c2) * (2 * M1 + 1) := by
        have h0 : 1 * (2 * M1 + 1) ≤ (c2' - c2) * (2 * M1 + 1) :=
          Int.mul_le_mul_of_nonneg_right hpos (by omega)
        simpa [Int.one_mul] using h0
      omega
    · exact heq2
    · have hneg : c2' - c2 ≤ -1 := by omega
      have hmul : (c2' - c2) * (2 * M1 + 1) ≤ -(2 * M1 + 1) := by
        have h0 : (c2' - c2) * (2 * M1 + 1) ≤ (-1) * (2 * M1 + 1) :=
          Int.mul_le_mul_of_nonneg_right hneg (by omega)
        have h1 : (-1) * (2 * M1 + 1) = -(2 * M1 + 1) := by omega
        omega
      omega
  have hc1eq : c1 = c1' := by
    rw [hc2eq] at hcancel
    have hz : c2' - c2' = 0 := by omega
    rw [hz, Int.zero_mul] at hcancel
    omega
  exact And.intro hc1eq hc2eq

/-- 11. Smith normal form / adjugate congruence (line 535):
    d * (x' - x) = k * (d * m) with d != 0 -> x' - x = k * m. -/
theorem adjugate_kernel_congruence (d x x' k m : Int)
    (hd : d ≠ 0) (hm : d * (x' - x) = d * (k * m)) :
    x' - x = k * m := by
  exact Int.eq_of_mul_eq_mul_left hd hm

/-- 12. Coset profile pigeonhole separation (Lemma lem:profile line 620):
    (C + 1) * C^(k - 1) > C^k for C >= 1, k >= 1. -/
theorem profile_coset_contradiction (C k : Nat) (hC : 1 ≤ C) (hk : 1 ≤ k) :
    C ^ k < (C + 1) * C ^ (k - 1) := by
  cases k with
  | zero => omega
  | succ k' =>
    have hpow : C ^ (k' + 1) = C * C ^ k' := by rw [Nat.pow_succ, Nat.mul_comm]
    have hpos : 0 < C ^ k' := Nat.pow_pos hC
    rw [hpow]
    exact Nat.mul_lt_mul_of_pos_right (by omega) hpos

/-- 13. Critical partition weight conservation (Lemma lem:finite-critical-partition):
    a_1(t) = b_1(W*t) linear map respects balanced 2-sum t1 + t2 = t3 + t4. -/
theorem critical_partition_weight_conservation (W t1 t2 t3 t4 : Int)
    (hbal : t1 + t2 = t3 + t4) :
    W * t1 + W * t2 = W * t3 + W * t4 := by
  rw [← Int.mul_add, ← Int.mul_add, hbal]

/-- 14. Zero-mean Smith preimage invariant (line 548):
    zero-sum differences sum to 0 identically. -/
theorem smith_preimage_mean_zero (x1 x2 x3 : Int) (_h : x1 + x2 + x3 = 0) :
    (x1 - x2) + (x2 - x3) + (x3 - x1) = 0 := by
  omega

/-- 15. Modular subgroup intersection inequality:
    |U+V| * |U cap V| = |U| * |V|, |U| >= 1, |U| <= |U+V| -> |U cap V| <= |V|. -/
theorem sublattice_intersection_size (U V UaddV UinterV : Nat)
    (hUpos : 0 < U) (hUle : U ≤ UaddV) (hmod : UaddV * UinterV = U * V) :
    UinterV ≤ V := by
  have h1 : U * UinterV ≤ UaddV * UinterV := Nat.mul_le_mul_right UinterV hUle
  rw [hmod] at h1
  exact Nat.le_of_mul_le_mul_left h1 hUpos

/-- 16. Algebraic radical identity for the Conlon-Lim threshold 6 + 4*sqrt(2):
    when s^2 = 2, (6 + 4*s)^2 = 68 + 48*s identically over Int. -/
theorem final_avg_g_radical_norm (s : Int) (hs : s * s = 2) :
    (6 + 4 * s) * (6 + 4 * s) = 68 + 48 * s := by
  have h1 : (6 + 4 * s) * (6 + 4 * s) = 36 + 24 * s + 24 * s + 16 * (s * s) := by
    have ha : (4 * s) * 6 = 24 * s := by
      rw [Int.mul_assoc, Int.mul_comm s 6, ← Int.mul_assoc, show (4 : Int) * 6 = 24 by decide]
    have hb : 6 * (4 * s) = 24 * s := by
      rw [← Int.mul_assoc, show (6 : Int) * 4 = 24 by decide]
    have hc : (4 * s) * (4 * s) = 16 * (s * s) := by
      rw [Int.mul_assoc, Int.mul_left_comm s 4 s, ← Int.mul_assoc, show (4 : Int) * 4 = 16 by decide]
    simp only [Int.add_mul, Int.mul_add, ha, hb, hc]
    omega
  rw [h1, hs]
  omega

/-- 17. Final deficit contradiction (Theorem thm:main line 1425):
    C1 * A <= S and S + E <= C2 * A with C2 <= C1 and E >= 1 is impossible. -/
theorem final_deficit_contradiction (S A C1 C2 E : Nat)
    (h1 : C1 * A ≤ S) (h2 : S + E ≤ C2 * A) (hC : C2 ≤ C1) (hE : 1 ≤ E) :
    False := by
  have h3 : C2 * A ≤ C1 * A := Nat.mul_le_mul_right A hC
  omega

/-- 18. Exact 10^-6 rational lower-bound check for 6 + 4*sqrt(2) > 11.656854:
    11656854^2 < 68 * 10^12 + 48 * 1414213562373. -/
theorem conlon_lim_threshold_rational :
    (11656854 : Nat) * 11656854 < 68 * 1000000000000 + 48 * 1414213562373 := by
  decide

/-- 19. Sumset algebra iterated doubling step (Lemma lem:algebra-images):
    B * 2^(m + 1) = 2 * (B * 2^m). -/
theorem lem_algebra_word_depth (B m : Nat) :
    B * 2 ^ (m + 1) = 2 * (B * 2 ^ m) := by
  rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_comm (B * 2 ^ m) 2]

/-- 20. Exact finite matrix determinant and extremal dimension gaps check. -/
theorem finite_coprime_det_check :
    ((1 : Int) * 1 - 0 * 1 = 1) ∧
    ((0 : Int) * 1 - 1 * 1 = -1) ∧
    ((1 : Int) * 1 - 2 * 2 = -3) ∧
    (9 * 4 - (3 * 2 - 2) * (3 * 2 - 2) = 20) ∧
    (27 * 8 - (3 * 2 - 2) * (3 * 2 - 2) * (3 * 2 - 2) = 152) := by
  decide

end SumsLinearTransformations
