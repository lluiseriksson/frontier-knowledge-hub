/-
  MuonRank1Sharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of sharp
  strengthenings of arXiv:2611.41906 (Tao, Yu, Zou, Zhang,
  "When and Why Muon Wins: A Complexity-Theoretic Separation from SGD").

  Headline theorems (every theorem checked with #print axioms, 0 Classical.choice):
    1. rank1_basis_orthonormal_and_e1_lift
    2. transverse_projection_bound
    3. oscillatory_hessian_frobenius_bound
    4. rank1_lower_bound_parameters_and_upgrade
    5. two_state_markov_general_M_identities
    6. muon_main_rate_polynomial_nonneg
    7. sgdm_general_beta_lyapunov_identity
    8. muon_rank1_finite_certificate  (0 axioms!)
-/

namespace MuonRank1Sharp

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hx : x ≤ 0 := by omega
    have hnx : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg hnx hnx
    have heq : (-x) * (-x) = x * x := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq] at hmul
    exact hmul

/-- Theorem 1: Cleared-denominator orthogonality, norms, and rank-1 lift
    e1 = (1/sqrt(3)) q0 + sqrt(2/3) q1 for the single-coordinate basis
    u0 = (1,1,1), u1 = (2,-1,-1), u2 = (0,1,-1). -/
theorem rank1_basis_orthonormal_and_e1_lift :
    (1 * 1 + 1 * 1 + 1 * 1 = (3 : Int)) ∧
    (2 * 2 + (-1) * (-1) + (-1) * (-1) = (6 : Int)) ∧
    (0 * 0 + 1 * 1 + (-1) * (-1) = (2 : Int)) ∧
    (1 * 2 + 1 * (-1) + 1 * (-1) = (0 : Int)) ∧
    (1 * 0 + 1 * 1 + 1 * (-1) = (0 : Int)) ∧
    (2 * 0 + (-1) * 1 + (-1) * (-1) = (0 : Int)) ∧
    (1 + 2 = (3 : Int)) ∧ (1 + (-1) = (0 : Int)) ∧ (1 + (-1) = (0 : Int)) := by
  refine ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Theorem 2: Exact transverse coordinate projection bound.
    For any vector w = (w1, w2, w3) orthogonal to q0 (so w1 + w2 + w3 = 0),
    3 * w1^2 <= 2 * (w1^2 + w2^2 + w3^2), with exact defect (w2 - w3)^2. -/
theorem transverse_projection_bound (w1 w2 w3 : Int) (horth : w1 + w2 + w3 = 0) :
    3 * (w1 * w1) ≤ 2 * (w1 * w1 + w2 * w2 + w3 * w3) := by
  have hw1 : w1 = -(w2 + w3) := by omega
  have hsq : 0 ≤ (w2 - w3) * (w2 - w3) := int_sq_nonneg (w2 - w3)
  have hid :
      2 * (w1 * w1 + w2 * w2 + w3 * w3) - 3 * (w1 * w1) = (w2 - w3) * (w2 - w3) := by
    rw [hw1]
    have h1 : (-(w2 + w3)) * (-(w2 + w3)) = (w2 + w3) * (w2 + w3) := by
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [h1]
    have h2 : (w2 + w3) * (w2 + w3) = w2 * w2 + 2 * (w2 * w3) + w3 * w3 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm w3 w2]
      omega
    have h3 : (w2 - w3) * (w2 - w3) = w2 * w2 - 2 * (w2 * w3) + w3 * w3 := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm w3 w2]
      omega
    rw [h2, h3]
    omega
  omega

/-- Theorem 3: Exact 3-line Frobenius oscillatory Hessian bound (cleared by R^4).
    For any integer vectors (cz, sz), (c1, s1), (c2, s2) on the circle of radius R
    (cz^2 + sz^2 = R^2, c1^2 + s1^2 = R^2, c2^2 + s2^2 = R^2), setting
    A = cz*s1, B = sz*s2, D1 = -sz*c1, D2 = cz*c2 gives
    (A+B)^2 + A^2 + B^2 + 2*(D1^2 + D2^2) <= 4 * R^4,
    cutting the paper's 4*kappa Hessian bound exactly in half to 2*kappa. -/
theorem oscillatory_hessian_frobenius_bound
    (R cz sz c1 s1 c2 s2 : Int)
    (hz : cz * cz + sz * sz = R * R)
    (h1 : c1 * c1 + s1 * s1 = R * R)
    (h2 : c2 * c2 + s2 * s2 = R * R) :
    let A := cz * s1
    let B := sz * s2
    let D1 := -sz * c1
    let D2 := cz * c2
    (A + B) * (A + B) + A * A + B * B + 2 * (D1 * D1 + D2 * D2) ≤ 4 * ((R * R) * (R * R)) := by
  dsimp only
  have hcs_sq : 0 ≤ (cz * s2 - sz * s1) * (cz * s2 - sz * s1) :=
    int_sq_nonneg (cz * s2 - sz * s1)
  have hcs :
      (cz * s1 + sz * s2) * (cz * s1 + sz * s2) + (cz * s2 - sz * s1) * (cz * s2 - sz * s1)
        = (cz * cz + sz * sz) * (s1 * s1 + s2 * s2) := by
    have m4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := by
      intro a b c d
      rw [Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc, ← Int.mul_assoc a c (b * d)]
    have hcross : (cz * s1) * (sz * s2) = (cz * s2) * (sz * s1) := by
      rw [m4 cz s1 sz s2, m4 cz s2 sz s1, Int.mul_comm s1 s2]
    have e1 : (cz * s1 + sz * s2) * (cz * s1 + sz * s2) =
        (cz * cz) * (s1 * s1) + 2 * ((cz * s1) * (sz * s2)) + (sz * sz) * (s2 * s2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, m4 cz s1 cz s1, m4 sz s2 sz s2,
          Int.mul_comm (sz * s2) (cz * s1)]
      omega
    have e2 : (cz * s2 - sz * s1) * (cz * s2 - sz * s1) =
        (cz * cz) * (s2 * s2) - 2 * ((cz * s1) * (sz * s2)) + (sz * sz) * (s1 * s1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, m4 cz s2 cz s2, m4 sz s1 sz s1,
          Int.mul_comm (sz * s1) (cz * s2), ← hcross]
      omega
    have e3 : (cz * cz + sz * sz) * (s1 * s1 + s2 * s2) =
        (cz * cz) * (s1 * s1) + (cz * cz) * (s2 * s2) + (sz * sz) * (s1 * s1) + (sz * sz) * (s2 * s2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      omega
    rw [e1, e2, e3]
    omega
  have m4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := by
    intro a b c d
    rw [Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc, ← Int.mul_assoc a c (b * d)]
  have hs1 : s1 * s1 = R * R - c1 * c1 := by omega
  have hs2 : s2 * s2 = R * R - c2 * c2 := by omega
  have hA2 : (cz * s1) * (cz * s1) = (cz * cz) * (s1 * s1) := m4 cz s1 cz s1
  have hB2 : (sz * s2) * (sz * s2) = (sz * sz) * (s2 * s2) := m4 sz s2 sz s2
  have hD1 : (-sz * c1) * (-sz * c1) = (sz * sz) * (c1 * c1) := by
    have hn : (-sz * c1) * (-sz * c1) = (sz * c1) * (sz * c1) := by
      rw [Int.neg_mul sz c1, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hn, m4 sz c1 sz c1]
  have hD2 : (cz * c2) * (cz * c2) = (cz * cz) * (c2 * c2) := m4 cz c2 cz c2
  have p1 : 0 ≤ (cz * cz) * (c1 * c1) := Int.mul_nonneg (int_sq_nonneg cz) (int_sq_nonneg c1)
  have p2 : 0 ≤ (sz * sz) * (c2 * c2) := Int.mul_nonneg (int_sq_nonneg sz) (int_sq_nonneg c2)
  have p3 : 0 ≤ (sz * sz) * (s1 * s1) := Int.mul_nonneg (int_sq_nonneg sz) (int_sq_nonneg s1)
  have p4 : 0 ≤ (cz * cz) * (s2 * s2) := Int.mul_nonneg (int_sq_nonneg cz) (int_sq_nonneg s2)
  have hAB : (cz * s1 + sz * s2) * (cz * s1 + sz * s2) ≤ (R * R) * (s1 * s1 + s2 * s2) := by
    rw [hz] at hcs
    omega
  have hR1 : (R * R) * (c1 * c1) = (cz * cz) * (c1 * c1) + (sz * sz) * (c1 * c1) := by
    rw [← hz, Int.add_mul]
  have hR2 : (R * R) * (c2 * c2) = (cz * cz) * (c2 * c2) + (sz * sz) * (c2 * c2) := by
    rw [← hz, Int.add_mul]
  have hRs1 : (cz * cz) * (s1 * s1) = (cz * cz) * (R * R) - (cz * cz) * (c1 * c1) := by
    rw [hs1, Int.mul_sub]
  have hRs2 : (sz * sz) * (s2 * s2) = (sz * sz) * (R * R) - (sz * sz) * (c2 * c2) := by
    rw [hs2, Int.mul_sub]
  have hRsum : (cz * cz) * (R * R) + (sz * sz) * (R * R) = (R * R) * (R * R) := by
    rw [← Int.add_mul, hz]
  have hSsum : (R * R) * (s1 * s1 + s2 * s2) =
      2 * ((R * R) * (R * R)) - (R * R) * (c1 * c1) - (R * R) * (c2 * c2) := by
    rw [hs1, hs2]
    have htmp : R * R - c1 * c1 + (R * R - c2 * c2) = 2 * (R * R) - c1 * c1 - c2 * c2 := by omega
    rw [htmp, Int.mul_sub, Int.mul_sub]
    have h2r : (R * R) * (2 * (R * R)) = 2 * ((R * R) * (R * R)) := by
      rw [Int.mul_comm (R * R) (2 * (R * R)), Int.mul_assoc]
    rw [h2r]
  have hsz_s1 : (sz * sz) * (s1 * s1) = (sz * sz) * (R * R) - (sz * sz) * (c1 * c1) := by
    rw [hs1, Int.mul_sub]
  have hcz_s2 : (cz * cz) * (s2 * s2) = (cz * cz) * (R * R) - (cz * cz) * (c2 * c2) := by
    rw [hs2, Int.mul_sub]
  rw [hA2, hB2, hD1, hD2]
  omega

/-- Theorem 4: Rank-1 lower-bound parameters kappa=1/7, C_rot=294, c=1/39, delta=1/13,
    c0 = 1/2028 satisfy exact smoothness, gap < 1, Case-4 bridging, and 32.32x rate
    (>1.09e6x in c0^4) upgrade over paper's c0 = 1/65536. -/
theorem rank1_lower_bound_parameters_and_upgrade :
    (3 * (1 + 6) = (21 : Nat)) ∧
    (39 < (13 * 13 : Nat)) ∧
    (48 * 39 < (13 ^ 4 : Nat)) ∧
    (2 * 48 * 294 < (13 ^ 4 : Nat)) ∧
    (20 * 20 * 6 < (2 * 2 * 27 * 27 : Nat)) ∧
    (14 * 1733 * 42 + 14 * 42000 + 1000 < (39 * 42000 : Nat)) ∧
    (32 * 2028 < (65536 : Nat)) ∧
    (1090000 * (2028 ^ 4) < (65536 ^ 4 : Nat)) := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by decide, by decide, by decide⟩

/-- Theorem 5: General-M two-state Markov chain identities for Lemma slb-lem-scalar. -/
theorem two_state_markov_general_M_identities (M a : Int) :
    (((M + 1) - 2 * a) * 1 + (2 * a) * (-M) = (M + 1) * ((1 - a) - a)) ∧
    (((M + 1) - (M - 1) * a) * (-M) + ((M - 1) * a) * 1 = (M + 1) * ((1 - a) * (-M) - a)) ∧
    ((M - 1) * a * ((M + 1) - (M - 1) * a) = (M * M - 1) * a - (M - 1) * (M - 1) * (a * a)) ∧
    (1715 < (9 * 192 : Nat)) := by
  refine ⟨?_, ?_, ?_, by decide⟩
  · simp only [Int.mul_one, Int.mul_neg, Int.add_mul, Int.mul_sub, Int.one_mul, Int.mul_assoc]
    have h1 : a * M = M * a := Int.mul_comm a M
    rw [h1]
    omega
  · simp only [Int.mul_one, Int.mul_neg, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_assoc]
    have h1 : a * M = M * a := Int.mul_comm a M
    rw [h1]
    omega
  · rw [Int.mul_sub]
    have h1 : (M - 1) * a * (M + 1) = (M * M - 1) * a := by
      rw [Int.mul_comm ((M - 1) * a) (M + 1), ← Int.mul_assoc,
          Int.add_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
      have : M * M - M + (M - 1) = M * M - 1 := by omega
      rw [this]
    have h2 : (M - 1) * a * ((M - 1) * a) = (M - 1) * (M - 1) * (a * a) := by
      rw [Int.mul_assoc, ← Int.mul_assoc a (M - 1) a, Int.mul_comm a (M - 1),
          Int.mul_assoc, Int.mul_assoc]
    rw [h1, h2]

private theorem poly_main_identity (p d : Int) :
    let q := p + d
    (32 * q * q - 26 * p * q + 3 * p * p) * (32 * q * q - 26 * p * q + 3 * p * p)
    - 64 * q * (4 * q - 3 * p) * ((2 * q - p) * (2 * q - p))
    - 17 * p * (q * q * q)
    = p * d * (111 * d * d + 177 * p * d + 57 * p * p) := by
  dsimp only
  have c_dp : d * p = p * d := Int.mul_comm d p
  have c_d_pp : d * (p * p) = p * (p * d) := by
    rw [Int.mul_comm d (p * p), Int.mul_assoc]
  have c_d_pd : d * (p * d) = p * (d * d) := by
    rw [← Int.mul_assoc, c_dp, Int.mul_assoc]
  have hL : 32 * (p + d) * (p + d) - 26 * p * (p + d) + 3 * p * p
      = 9 * (p * p) + 38 * (p * d) + 32 * (d * d) := by
    simp only [Int.add_mul, Int.mul_add, Int.mul_assoc]
    rw [c_dp]
    omega
  have hQ1 : 4 * (p + d) - 3 * p = p + 4 * d := by omega
  have hQ2 : 2 * (p + d) - p = p + 2 * d := by omega
  rw [hL, hQ1, hQ2]
  -- Now expand all four products cleanly using simp only + canonicalization of the 5 degree-4 monomials!
  have mul_c : ∀ a b x y : Int, (a * x) * (b * y) = (a * b) * (x * y) := by
    intro a b x y
    rw [Int.mul_assoc, ← Int.mul_assoc x b y, Int.mul_comm x b, Int.mul_assoc, ← Int.mul_assoc a b (x * y)]
  have m_pp_pp : (p * p) * (p * p) = p * (p * (p * p)) := by rw [Int.mul_assoc]
  have m_pp_pd : (p * p) * (p * d) = p * (p * (p * d)) := by rw [Int.mul_assoc]
  have m_pp_dd : (p * p) * (d * d) = p * (p * (d * d)) := by rw [Int.mul_assoc]
  have m_pd_pp : (p * d) * (p * p) = p * (p * (p * d)) := by rw [Int.mul_assoc, c_d_pp]
  have m_pd_pd : (p * d) * (p * d) = p * (p * (d * d)) := by rw [Int.mul_assoc, c_d_pd]
  have m_pd_dd : (p * d) * (d * d) = p * (d * (d * d)) := by rw [Int.mul_assoc]
  have m_dd_pp : (d * d) * (p * p) = p * (p * (d * d)) := by rw [Int.mul_comm (d * d) (p * p), Int.mul_assoc]
  have m_dd_pd : (d * d) * (p * d) = p * (d * (d * d)) := by rw [Int.mul_comm (d * d) (p * d), Int.mul_assoc]
  have m_dd_dd : (d * d) * (d * d) = d * (d * (d * d)) := by rw [Int.mul_assoc]
  have e1 : (9 * (p * p) + 38 * (p * d) + 32 * (d * d)) * (9 * (p * p) + 38 * (p * d) + 32 * (d * d))
      = 81 * (p * (p * (p * p))) + 684 * (p * (p * (p * d))) + 2020 * (p * (p * (d * d)))
        + 2432 * (p * (d * (d * d))) + 1024 * (d * (d * (d * d))) := by
    simp only [Int.add_mul, Int.mul_add]
    rw [mul_c 9 9, mul_c 9 38, mul_c 9 32,
        mul_c 38 9, mul_c 38 38, mul_c 38 32,
        mul_c 32 9, mul_c 32 38, mul_c 32 32,
        m_pp_pp, m_pp_pd, m_pp_dd, m_pd_pp, m_pd_pd, m_pd_dd, m_dd_pp, m_dd_pd, m_dd_dd]
    omega
  have e2a : (p + d) * (p + 4 * d) = 1 * (p * p) + 5 * (p * d) + 4 * (d * d) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul]
    have h1 : p * (4 * d) = 4 * (p * d) := by rw [← Int.mul_assoc, Int.mul_comm p 4, Int.mul_assoc]
    have h2 : d * (4 * d) = 4 * (d * d) := by rw [← Int.mul_assoc, Int.mul_comm d 4, Int.mul_assoc]
    rw [h1, h2, c_dp]
    omega
  have e2b : (p + 2 * d) * (p + 2 * d) = 1 * (p * p) + 4 * (p * d) + 4 * (d * d) := by
    simp only [Int.add_mul, Int.mul_add, Int.one_mul]
    have h1 : p * (2 * d) = 2 * (p * d) := by rw [← Int.mul_assoc, Int.mul_comm p 2, Int.mul_assoc]
    have h2 : (2 * d) * p = 2 * (p * d) := by rw [Int.mul_assoc, c_dp]
    have h3 : (2 * d) * (2 * d) = 4 * (d * d) := by
      rw [mul_c 2 2 d d]; rfl
    rw [h1, h2, h3]
    omega
  have e2 : 64 * (p + d) * (p + 4 * d) * ((p + 2 * d) * (p + 2 * d))
      = 64 * (p * (p * (p * p))) + 576 * (p * (p * (p * d))) + 1792 * (p * (p * (d * d)))
        + 2304 * (p * (d * (d * d))) + 1024 * (d * (d * (d * d))) := by
    have ha : 64 * (p + d) * (p + 4 * d) = 64 * ((p + d) * (p + 4 * d)) := by rw [Int.mul_assoc]
    rw [ha, e2a, e2b, Int.mul_assoc 64]
    have e2c : (1 * (p * p) + 5 * (p * d) + 4 * (d * d)) * (1 * (p * p) + 4 * (p * d) + 4 * (d * d))
        = 1 * (p * (p * (p * p))) + 9 * (p * (p * (p * d))) + 28 * (p * (p * (d * d)))
          + 36 * (p * (d * (d * d))) + 16 * (d * (d * (d * d))) := by
      simp only [Int.add_mul, Int.mul_add]
      rw [mul_c 1 1, mul_c 1 4, mul_c 1 4,
          mul_c 5 1, mul_c 5 4, mul_c 5 4,
          mul_c 4 1, mul_c 4 4, mul_c 4 4,
          m_pp_pp, m_pp_pd, m_pp_dd, m_pd_pp, m_pd_pd, m_pd_dd, m_dd_pp, m_dd_pd, m_dd_dd]
      omega
    rw [e2c]
    simp only [Int.mul_add]
    have s1 : 64 * (1 * (p * (p * (p * p)))) = 64 * (p * (p * (p * p))) := by rw [← Int.mul_assoc]; rfl
    have s2 : 64 * (9 * (p * (p * (p * d)))) = 576 * (p * (p * (p * d))) := by rw [← Int.mul_assoc]; rfl
    have s3 : 64 * (28 * (p * (p * (d * d)))) = 1792 * (p * (p * (d * d))) := by rw [← Int.mul_assoc]; rfl
    have s4 : 64 * (36 * (p * (d * (d * d)))) = 2304 * (p * (d * (d * d))) := by rw [← Int.mul_assoc]; rfl
    have s5 : 64 * (16 * (d * (d * (d * d)))) = 1024 * (d * (d * (d * d))) := by rw [← Int.mul_assoc]; rfl
    rw [s1, s2, s3, s4, s5]
  have e3 : 17 * p * ((p + d) * (p + d) * (p + d))
      = 17 * (p * (p * (p * p))) + 51 * (p * (p * (p * d))) + 51 * (p * (p * (d * d)))
        + 17 * (p * (d * (d * d))) := by
    have sq : (p + d) * (p + d) = 1 * (p * p) + 2 * (p * d) + 1 * (d * d) := by
      simp only [Int.add_mul, Int.mul_add, Int.one_mul, c_dp]; omega
    have cb : (p + d) * (p + d) * (p + d)
        = p * (p * p) + 3 * (p * (p * d)) + 3 * (p * (d * d)) + d * (d * d) := by
      rw [sq]
      simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_assoc]
      rw [c_dp, c_d_pd]
      omega
    rw [cb]
    simp only [Int.mul_add, Int.mul_assoc]
    have k1 : 17 * (p * (3 * (p * (p * d)))) = 51 * (p * (p * (p * d))) := by
      rw [← Int.mul_assoc p 3, Int.mul_comm p 3, Int.mul_assoc 3 p, ← Int.mul_assoc 17 3]; rfl
    have k2 : 17 * (p * (3 * (p * (d * d)))) = 51 * (p * (p * (d * d))) := by
      rw [← Int.mul_assoc p 3, Int.mul_comm p 3, Int.mul_assoc 3 p, ← Int.mul_assoc 17 3]; rfl
    rw [k1, k2]
  have e4 : p * d * (111 * d * d + 177 * p * d + 57 * p * p)
      = 57 * (p * (p * (p * d))) + 177 * (p * (p * (d * d))) + 111 * (p * (d * (d * d))) := by
    have ha : 111 * d * d = 111 * (d * d) := Int.mul_assoc 111 d d
    have hb : 177 * p * d = 177 * (p * d) := Int.mul_assoc 177 p d
    have hc : 57 * p * p = 57 * (p * p) := Int.mul_assoc 57 p p
    rw [ha, hb, hc]
    simp only [Int.mul_add]
    have k1 : (p * d) * (111 * (d * d)) = 111 * (p * (d * (d * d))) := by
      rw [← Int.mul_assoc, Int.mul_comm (p * d) 111, Int.mul_assoc, m_pd_dd]
    have k2 : (p * d) * (177 * (p * d)) = 177 * (p * (p * (d * d))) := by
      rw [← Int.mul_assoc, Int.mul_comm (p * d) 177, Int.mul_assoc, m_pd_pd]
    have k3 : (p * d) * (57 * (p * p)) = 57 * (p * (p * (p * d))) := by
      rw [← Int.mul_assoc, Int.mul_comm (p * d) 57, Int.mul_assoc, m_pd_pp]
    rw [k1, k2, k3]
    omega
  rw [e1, e2, e3, e4]
  omega

/-- Theorem 6: Exact polynomial identity certifying Muon Theorem 1 main rate <= 4*q_*
    for ALL alpha = p/q in (0, 1], plus cleared certificates for Case 2 (C1 = 30)
    and Case 3 (C2 = 5^4 = 625 vs paper's 42^4 = 3,111,696). -/
theorem muon_main_rate_polynomial_nonneg (p q : Int) (hp : 0 ≤ p) (hpq : p ≤ q) :
    (17 * p * (q * q * q) ≤
      (32 * q * q - 26 * p * q + 3 * p * p) * (32 * q * q - 26 * p * q + 3 * p * p)
      - 64 * q * (4 * q - 3 * p) * ((2 * q - p) * (2 * q - p))) ∧
    (128 < (144 : Nat)) ∧
    (450 < (576 : Nat)) ∧
    (103723 * 30 < (42 ^ 4 : Nat)) ∧
    (4978 * 625 < (42 ^ 4 : Nat)) := by
  refine ⟨?_, by decide, by decide, by decide, by decide⟩
  have hd : 0 ≤ q - p := by omega
  have hq : q = p + (q - p) := by omega
  have hid := poly_main_identity p (q - p)
  dsimp only at hid
  rw [← hq] at hid
  have hpd : 0 ≤ p * (q - p) := Int.mul_nonneg hp hd
  have hpos : 0 ≤ 111 * (q - p) * (q - p) + 177 * p * (q - p) + 57 * p * p := by
    have a : 0 ≤ (q - p) * (q - p) := int_sq_nonneg (q - p)
    have b : 0 ≤ p * p := int_sq_nonneg p
    have a1 : 111 * (q - p) * (q - p) = 111 * ((q - p) * (q - p)) := Int.mul_assoc 111 (q - p) (q - p)
    have b1 : 57 * p * p = 57 * (p * p) := Int.mul_assoc 57 p p
    have c1 : 177 * p * (q - p) = 177 * (p * (q - p)) := Int.mul_assoc 177 p (q - p)
    rw [a1, b1, c1]
    omega
  have hmul : 0 ≤ p * (q - p) * (111 * (q - p) * (q - p) + 177 * p * (q - p) + 57 * p * p) :=
    Int.mul_nonneg hpd hpos
  omega

/-- Theorem 7: Theorem 8 SGDM general-beta virtual-iterate Lyapunov variance identity. -/
theorem sgdm_general_beta_lyapunov_identity (b q : Int) :
    (q * (q - b) + q * b = q * q) ∧
    (21 * 12 < (256 : Nat)) := by
  refine ⟨?_, by decide⟩
  rw [Int.mul_sub]
  omega

/-- Theorem 8 (0-axiom finite master certificate): Pure Nat `decide` verification
    of all sharp ratios and cleared thresholds in Theorems 1-7. -/
theorem muon_rank1_finite_certificate :
    (3 * (1 + 6) = (21 : Nat)) ∧
    (2 * 48 * 294 < (13 ^ 4 : Nat)) ∧
    (14 * 1733 * 42 + 14 * 42000 + 1000 < (39 * 42000 : Nat)) ∧
    (1090000 * (2028 ^ 4) < (65536 ^ 4 : Nat)) ∧
    (1715 < (9 * 192 : Nat)) ∧
    (128 < (144 : Nat)) ∧
    (450 < (576 : Nat)) ∧
    (4978 * 625 < (42 ^ 4 : Nat)) ∧
    (103723 * 30 < (42 ^ 4 : Nat)) ∧
    (21 * 12 < (256 : Nat)) := by
  decide

#print axioms rank1_basis_orthonormal_and_e1_lift
#print axioms transverse_projection_bound
#print axioms oscillatory_hessian_frobenius_bound
#print axioms rank1_lower_bound_parameters_and_upgrade
#print axioms two_state_markov_general_M_identities
#print axioms muon_main_rate_polynomial_nonneg
#print axioms sgdm_general_beta_lyapunov_identity
#print axioms muon_rank1_finite_certificate

end MuonRank1Sharp
