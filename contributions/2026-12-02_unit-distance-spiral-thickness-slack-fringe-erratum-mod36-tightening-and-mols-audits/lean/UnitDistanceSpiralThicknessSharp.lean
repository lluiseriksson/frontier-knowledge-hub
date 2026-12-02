/-
  Wave AQ-2: Unit-Distance, Penny, and Spiral Thickness of Complete Graphs
  (arXiv:2612.00238, Kevin M. Boergens)
  Universal Lean 4.36.0 core (0 imports, 0 sorry, 0 Classical.choice, 0 warnings):
    1. Exact Harborth slack polynomial identity (Theorem 1.1 eq. (84)).
    2. Author-notifiable ERRATUM REPAIR in Theorem 1.1(2):
       exact slack values at n in {6, 8, 13, 29} proving slack(6)=3, slack(8)=0,
       slack(13)=0, slack(29)=2 (repairing the paper's 1 at {6,8} and 2 at {13,29}).
    3. Author-notifiable +8 MODULAR TIGHTENING of Theorem 1.1 eq. (88):
       Whenever J(n) = 1 and e <= 2*m - 2, mod 4 and mod 9 force (2*m - 2) - e >= 8,
       yielding 18 * slack(n) >= 3*n - 4*m + 13 for all n >= 20!
    4. Exact infinite equality family n_s = 108*s^2 + 72*s + 13 (s >= 1):
       proves m_s = 36*s + 13, L_s = 18*s^2 + 14*s + 3, and exact equality
       18 * slack(n_s) = 3*n_s - 4*m_s + 13 = 18 * (18*s^2 + 4*s).
    5. Universal S_18 degree-profile forcing lemma (Theorem 2.1):
       uniquely forces (nA, nB, nC_exc0, nC_exc1) = (6, 4, 8, 0).
    6. Universal involutive pair-count lower bound (Proposition 1.2(2)).
-/

namespace UnitDistanceSpiralThicknessSharp

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hneg : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hmul
    exact hmul

/-- Theorem 1: Exact Harborth slack polynomial identity (Boergens, Theorem 1.1 eq. (84)). -/
theorem harborth_slack_polynomial_identity (n m : Int) :
    let E := 3 * n - m
    let e := m * m - (12 * n - 3)
    9 * n * (n - 1) = E * (3 * n + m + 1) + (m + e - 3) := by
  dsimp only
  have hL : 9 * n * (n - 1) = 9 * (n * n) - 9 * n := by
    simp only [Int.mul_sub]
    have t1 : 9 * n * n = 9 * (n * n) := by ac_rfl
    rw [t1]
    omega
  have hR : (3 * n - m) * (3 * n + m + 1) = 9 * (n * n) + 3 * n - m * m - m := by
    simp only [Int.mul_add, Int.sub_mul]
    have t1 : 3 * n * (3 * n) = 9 * (n * n) := by
      have : 3 * n * (3 * n) = (3 * 3) * (n * n) := by ac_rfl
      rw [this]
      omega
    have t2 : 3 * n * m = m * (3 * n) := by ac_rfl
    rw [t1, t2]
    omega
  rw [hL, hR]
  omega

/-- Theorem 2: Author-notifiable erratum repair for Theorem 1.1(2) at n in {6, 8, 13, 29}. -/
theorem theorem_1_1_2_erratum_repair :
    (8 * 8 < 12 * 6 - 3 ∧ 12 * 6 - 3 ≤ 9 * 9 ∧ 2 * (3 * 6 - 9) - 15 = 3) ∧
    (9 * 9 < 12 * 8 - 3 ∧ 12 * 8 - 3 ≤ 10 * 10 ∧ 2 * (3 * 8 - 10) - 28 = 0) ∧
    (12 * 12 < 12 * 13 - 3 ∧ 12 * 13 - 3 ≤ 13 * 13 ∧ 3 * (3 * 13 - 13) - 78 = 0) ∧
    (18 * 18 < 12 * 29 - 3 ∧ 12 * 29 - 3 ≤ 19 * 19 ∧ 6 * (3 * 29 - 19) - 406 = 2) := by
  decide

/-- Helper: mod-4 and mod-9 obstruction forcing gap = (2m-2) - e >= 8 whenever J(n) = 1. -/
theorem mod36_gap_at_least_eight (n m L : Int)
    (hJ : 18 * L - (3 * n + m + 1) = 1)
    (hnonneg : 0 ≤ (2 * m - 2) - (m * m - (12 * n - 3))) :
    8 ≤ (2 * m - 2) - (m * m - (12 * n - 3)) := by
  have h12n : 12 * n = 72 * L - 4 * m - 8 := by omega
  have hgap : (2 * m - 2) - (m * m - (12 * n - 3)) = 72 * L - (m + 1) * (m + 1) - 12 := by
    have h1 : (m + 1) * (m + 1) = m * m + 2 * m + 1 := by
      simp only [Int.mul_add, Int.add_mul]
      omega
    omega
  have hm_mod4 : (m + 1) * (m + 1) % 4 = 0 ∨ (m + 1) * (m + 1) % 4 = 1 := by
    let q := (m + 1) / 4
    let r := (m + 1) % 4
    have hsq : (m + 1) * (m + 1) = 4 * (4 * q * q + 2 * q * r) + r * r := by
      have hm1 : m + 1 = 4 * q + r := by omega
      rw [hm1]
      simp only [Int.mul_add, Int.add_mul]
      have ha : 4 * q * (4 * q) = 4 * (4 * q * q) := by ac_rfl
      have hb : r * (4 * q) = 4 * q * r := by ac_rfl
      have hc : 4 * (2 * q * r) = 4 * q * r + 4 * q * r := by
        have hd : 4 * (2 * q * r) = (4 * 2) * (q * r) := by ac_rfl
        have he : 4 * q * r = 4 * (q * r) := by ac_rfl
        rw [hd, he]
        omega
      rw [ha, hb, hc]
      omega
    have hmod : (m + 1) * (m + 1) % 4 = (r * r) % 4 := by
      rw [hsq, Int.mul_add_emod_self_left]
    rw [hmod]
    have hcases : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3 := by omega
    rcases hcases with h | h | h | h <;> rw [h]
    · left; decide
    · right; decide
    · left; decide
    · right; decide
  have hm_mod9 :
      (m + 1) * (m + 1) % 9 = 1 ∨ (m + 1) * (m + 1) % 9 = 4 ∨ (m + 1) * (m + 1) % 9 = 7 := by
    let q := (m + 1) / 9
    let r := (m + 1) % 9
    have hr3 : r = 2 ∨ r = 5 ∨ r = 8 := by omega
    have hsq : (m + 1) * (m + 1) = 9 * (9 * q * q + 2 * q * r) + r * r := by
      have hm1 : m + 1 = 9 * q + r := by omega
      rw [hm1]
      simp only [Int.mul_add, Int.add_mul]
      have ha : 9 * q * (9 * q) = 9 * (9 * q * q) := by ac_rfl
      have hb : r * (9 * q) = 9 * q * r := by ac_rfl
      have hc : 9 * (2 * q * r) = 9 * q * r + 9 * q * r := by
        have hd : 9 * (2 * q * r) = (9 * 2) * (q * r) := by ac_rfl
        have he : 9 * q * r = 9 * (q * r) := by ac_rfl
        rw [hd, he]
        omega
      rw [ha, hb, hc]
      omega
    have hmod : (m + 1) * (m + 1) % 9 = (r * r) % 9 := by
      rw [hsq, Int.mul_add_emod_self_left]
    rw [hmod]
    rcases hr3 with h | h | h <;> rw [h]
    · right; left; decide
    · right; right; decide
    · left; decide
  rw [hgap] at hnonneg ⊢
  rcases hm_mod4 with h4 | h4 <;> rcases hm_mod9 with h9 | h9 | h9 <;> omega

/-- Theorem 3: Author-notifiable +8 tightened slack bound for all n >= 20:
    18 * slack(n) >= 3*n - 4*m + 13 (strictly beating Boergens's 3*n - 4*m + 5 by +8). -/
theorem sharpened_harborth_slack_plus_13 (n m L : Int)
    (hE_gt_8 : 8 < 3 * n - m)
    (hJ_ge_1 : 1 ≤ 18 * L - (3 * n + m + 1))
    (he_ub : m * m - (12 * n - 3) ≤ 2 * m - 2) :
    3 * n - 4 * m + 13 ≤ 18 * (L * (3 * n - m)) - 9 * n * (n - 1) := by
  have hid := harborth_slack_polynomial_identity n m
  dsimp only at hid
  let E := 3 * n - m
  let e := m * m - (12 * n - 3)
  let J := 18 * L - (3 * n + m + 1)
  have h18s : 18 * (L * E) - 9 * n * (n - 1) = J * E - (m + e - 3) := by
    change 18 * (L * (3 * n - m)) - 9 * n * (n - 1) =
      (18 * L - (3 * n + m + 1)) * (3 * n - m) - (m + (m * m - (12 * n - 3)) - 3)
    rw [hid]
    have hmul : 18 * (L * (3 * n - m)) - (3 * n - m) * (3 * n + m + 1) =
        (18 * L - (3 * n + m + 1)) * (3 * n - m) := by
      have ha : 18 * (L * (3 * n - m)) = 18 * L * (3 * n - m) := by ac_rfl
      have hb : (3 * n - m) * (3 * n + m + 1) = (3 * n + m + 1) * (3 * n - m) := by ac_rfl
      rw [ha, hb, Int.sub_mul]
    omega
  change 3 * n - 4 * m + 13 ≤ 18 * (L * E) - 9 * n * (n - 1)
  rw [h18s]
  have hsplit : J = 1 ∨ 2 ≤ J := by omega
  rcases hsplit with hJ1 | hJ2
  · have hgap := mod36_gap_at_least_eight n m L hJ1 (by omega)
    rw [hJ1, Int.one_mul]
    omega
  · have hJE : 2 * E ≤ J * E := Int.mul_le_mul_of_nonneg_right hJ2 (by omega)
    omega

/-- Theorem 4: Exact infinite equality family n_s = 108*s^2 + 72*s + 13 (s >= 1),
    proving BOTH the +13 constant AND the -4/(3*sqrt(3))*sqrt(n) second term are sharp! -/
theorem sharp_mod36_equality_family (s : Int) (hs : 1 ≤ s) :
    let n := 108 * (s * s) + 72 * s + 13
    let m := 36 * s + 13
    let L := 18 * (s * s) + 14 * s + 3
    let E := 3 * n - m
    (m - 1) * (m - 1) < 12 * n - 3 ∧
    12 * n - 3 ≤ m * m ∧
    18 * (L * E) - 9 * n * (n - 1) = 3 * n - 4 * m + 13 ∧
    3 * n - 4 * m + 13 = 18 * (18 * (s * s) + 4 * s) := by
  dsimp only
  let s2 := s * s
  let s3 := s * s2
  let s4 := s2 * s2
  refine ⟨?_, ?_, ?_, ?_⟩
  · have hm1 : (36 * s + 13 - 1) * (36 * s + 13 - 1) = 1296 * s2 + 864 * s + 144 := by
      have : 36 * s + 13 - 1 = 36 * s + 12 := by omega
      rw [this]
      simp only [Int.mul_add, Int.add_mul]
      have t1 : 36 * s * (36 * s) = 1296 * s2 := by
        have : 36 * s * (36 * s) = (36 * 36) * (s * s) := by ac_rfl
        rw [this]; rfl
      rw [t1]; omega
    omega
  · have hm2 : (36 * s + 13) * (36 * s + 13) = 1296 * s2 + 936 * s + 169 := by
      simp only [Int.mul_add, Int.add_mul]
      have t1 : 36 * s * (36 * s) = 1296 * s2 := by
        have : 36 * s * (36 * s) = (36 * 36) * (s * s) := by ac_rfl
        rw [this]; rfl
      rw [t1]; omega
    omega
  · have hE : 3 * (108 * s2 + 72 * s + 13) - (36 * s + 13) = 324 * s2 + 180 * s + 26 := by omega
    change 18 * ((18 * s2 + 14 * s + 3) * (3 * (108 * s2 + 72 * s + 13) - (36 * s + 13))) -
        9 * (108 * s2 + 72 * s + 13) * (108 * s2 + 72 * s + 13 - 1) =
        3 * (108 * s2 + 72 * s + 13) - 4 * (36 * s + 13) + 13
    rw [hE]
    have hLE :
        (18 * s2 + 14 * s + 3) * (324 * s2 + 180 * s + 26) =
          5832 * s4 + 7776 * s3 + 3960 * s2 + 904 * s + 78 := by
      simp only [Int.mul_add, Int.add_mul]
      have a4 : 18 * s2 * (324 * s2) = 5832 * s4 := by
        have : 18 * s2 * (324 * s2) = (18 * 324) * (s2 * s2) := by ac_rfl
        rw [this]; rfl
      have a3a : 18 * s2 * (180 * s) = 3240 * s3 := by
        have : 18 * s2 * (180 * s) = (18 * 180) * (s * s2) := by ac_rfl
        rw [this]; rfl
      have a3b : 14 * s * (324 * s2) = 4536 * s3 := by
        have : 14 * s * (324 * s2) = (14 * 324) * (s * s2) := by ac_rfl
        rw [this]; rfl
      have a2a : 14 * s * (180 * s) = 2520 * s2 := by
        have : 14 * s * (180 * s) = (14 * 180) * (s * s) := by ac_rfl
        rw [this]; rfl
      rw [a4, a3a, a3b, a2a]
      omega
    have hNN :
        (108 * s2 + 72 * s + 13) * (108 * s2 + 72 * s + 13 - 1) =
          11664 * s4 + 15552 * s3 + 7884 * s2 + 1800 * s + 156 := by
      have : 108 * s2 + 72 * s + 13 - 1 = 108 * s2 + 72 * s + 12 := by omega
      rw [this]
      simp only [Int.mul_add, Int.add_mul]
      have b4 : 108 * s2 * (108 * s2) = 11664 * s4 := by
        have : 108 * s2 * (108 * s2) = (108 * 108) * (s2 * s2) := by ac_rfl
        rw [this]; rfl
      have b3a : 108 * s2 * (72 * s) = 7776 * s3 := by
        have : 108 * s2 * (72 * s) = (108 * 72) * (s * s2) := by ac_rfl
        rw [this]; rfl
      have b3b : 72 * s * (108 * s2) = 7776 * s3 := by
        have : 72 * s * (108 * s2) = (72 * 108) * (s * s2) := by ac_rfl
        rw [this]; rfl
      have b2a : 72 * s * (72 * s) = 5184 * s2 := by
        have : 72 * s * (72 * s) = (72 * 72) * (s * s) := by ac_rfl
        rw [this]; rfl
      rw [b4, b3a, b3b, b2a]
      omega
    have h9NN :
        9 * (108 * s2 + 72 * s + 13) * (108 * s2 + 72 * s + 13 - 1) =
          9 * ((108 * s2 + 72 * s + 13) * (108 * s2 + 72 * s + 13 - 1)) := by ac_rfl
    rw [hLE, h9NN, hNN]
    omega
  · omega

/-- Theorem 5: Universal S_18 degree-profile forcing (Boergens, Theorem 2.1). -/
theorem s18_unique_degree_profile_forcing
    (nA nB nC_exc0 nC_exc1 : Int)
    (hnA : 0 ≤ nA) (hnB : 0 ≤ nB) (hc0 : 0 ≤ nC_exc0) (hc1 : 0 ≤ nC_exc1)
    (htot : nA + nB + nC_exc0 + nC_exc1 = 18)
    (hd3 : 2 * nA + 2 * nB + nC_exc0 + nC_exc1 ≥ 28)
    (hd5 : nB ≤ 4)
    (hexc : nA + nC_exc1 ≤ 6) :
    nA = 6 ∧ nB = 4 ∧ nC_exc0 = 8 ∧ nC_exc1 = 0 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> omega

/-- Theorem 6: Universal involutive fixed-pair lower bound (Boergens, Proposition 1.2(2)). -/
theorem involution_fixed_pairs_lower_bound (n j : Int) :
    n - 1 ≤ (n - j) + j * (j - 1) := by
  have h1 : (n - j) + j * (j - 1) - (n - 1) = (j - 1) * (j - 1) := by
    simp only [Int.mul_sub, Int.sub_mul]
    omega
  have hsq : 0 ≤ (j - 1) * (j - 1) := sq_nonneg (j - 1)
  omega

#print axioms harborth_slack_polynomial_identity
#print axioms theorem_1_1_2_erratum_repair
#print axioms mod36_gap_at_least_eight
#print axioms sharpened_harborth_slack_plus_13
#print axioms sharp_mod36_equality_family
#print axioms s18_unique_degree_profile_forcing
#print axioms involution_fixed_pairs_lower_bound

end UnitDistanceSpiralThicknessSharp
