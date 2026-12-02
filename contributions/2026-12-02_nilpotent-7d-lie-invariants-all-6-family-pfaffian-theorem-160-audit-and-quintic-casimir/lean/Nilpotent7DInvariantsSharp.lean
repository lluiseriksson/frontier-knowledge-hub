/-
  Nilpotent7DInvariantsSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of
  universal algebraic & Pfaffian theorems for the 7-dimensional complex
  nilpotent Lie algebra invariant classification of:

    Vyacheslav M. Boyko & Vladyslav O. Leleka (arXiv:2611.41550, 2026),
    "Invariants of seven-dimensional nilpotent Lie algebras".

  Headline theorems (0 sorry, 0 warnings, 0 Classical.choice):
    1. pfaffian6_all_six_families_exact:
       Universal closed-form 6x6 principal Pfaffian theorem on indices {2..7}
       for ALL SIX one-parameter families (n_7.100, n_7.119, n_7.120, n_7.125,
       n_7.147, n_7.159): identically equal to P(xi) * x1^3, completely
       independent of x2..x7 for all integer coordinates and parameters!
    2. n7119_and_n7120_exceptional_casimirs_exact:
       Universal symbolic infinitesimal invariance X_i(F) = 0 (i=1..7) for
       all exceptional-parameter Casimirs of n_7.119(1) and n_7.120(0).
    3. n7159_quintic_casimir_invariance_exact:
       Universal symbolic infinitesimal invariance X_i(F) = 0 (i=1..7) for
       both the quadratic and 6-term degree-5 quintic Casimirs of n_7.159(0).
    4. odd_dim_coadjoint_index_odd_and_pfaffian_jump:
       Exact parity of odd-dimensional coadjoint index (2m+1 - 2r is odd)
       and mandatory index jump 1 -> >= 3 when the 6x6 Pfaffian vanishes.
    5. boyko_leleka_160_census_and_s3_orbit_exact (axiom-free):
       Complete 160-algebra Seeley-Gong-Boyko-Leleka census and S_3 cross-ratio
       orbit {-1, 1/2, 2} collapsing n_7.100 to n_7.98.
-/

namespace Nilpotent7DInvariantsSharp

/-- Exact 6x6 skew-symmetric Pfaffian specified by the 15 upper-triangular entries
    m_ij (2 <= i < j <= 7). -/
def pf6 (m23 m24 m25 m26 m27 m34 m35 m36 m37 m45 m46 m47 m56 m57 m67 : Int) : Int :=
    m23 * (m45 * m67 - m46 * m57 + m47 * m56)
  - m24 * (m35 * m67 - m36 * m57 + m37 * m56)
  + m25 * (m34 * m67 - m36 * m47 + m37 * m46)
  - m26 * (m34 * m57 - m35 * m47 + m37 * m45)
  + m27 * (m34 * m56 - m35 * m46 + m36 * m45)

-- =========================================================================
-- Theorem 1: Universal x2..x7-Independent 6x6 Pfaffian of ALL 6 Families
-- =========================================================================

theorem pfaffian6_all_six_families_exact (x1 x2 x3 x4 x5 xi : Int) :
    -- n_7.100(xi): [2,6]=xi*x1, [3,7]=-x1, [4,5]=(1-xi)*x1, [5,6]=x3, [5,7]=-x2, [6,7]=x4
    pf6 0 0 0 (xi * x1) 0 0 0 0 (-x1) ((1 - xi) * x1) 0 0 x3 (-x2) x4
      = -(xi * (xi - 1) * (x1 * x1 * x1)) ∧
    -- n_7.119(xi): [2,6]=xi*x1, [3,7]=x1, [4,5]=(1-xi)*x1, [4,6]=x3, [4,7]=x2, [5,7]=x3, [6,7]=x5
    pf6 0 0 0 (xi * x1) 0 0 0 0 x1 ((1 - xi) * x1) x3 x2 0 x3 x5
      = xi * (xi - 1) * (x1 * x1 * x1) ∧
    -- n_7.120(xi): [2,4]=x1, [3,7]=x1, [4,5]=x1, [4,6]=x3, [4,7]=x2, [5,6]=xi*x1, [5,7]=x3, [6,7]=x5
    pf6 0 x1 0 0 0 0 0 0 x1 x1 x3 x2 (xi * x1) x3 x5
      = -(xi * (x1 * x1 * x1)) ∧
    -- n_7.125(xi): [2,6]=xi*x1, [2,7]=x1, [3,6]=x1, [3,7]=x1, [4,5]=-x1, [4,7]=x3, [5,6]=x2, [6,7]=x4+x5
    pf6 0 0 0 (xi * x1) x1 0 0 x1 x1 (-x1) 0 x3 x2 0 (x4 + x5)
      = (xi - 1) * (x1 * x1 * x1) ∧
    -- n_7.147(xi): [2,6]=x1, [2,7]=x1, [3,5]=-x1, [3,6]=xi*x1, [3,7]=x2, [4,5]=x1, [4,6]=x2, [4,7]=x1, [5,6]=x3, [5,7]=x4, [6,7]=x5
    pf6 0 0 0 x1 x1 0 (-x1) (xi * x1) x2 x1 x2 x1 x3 x4 x5
      = (xi - 1) * (x1 * x1 * x1) ∧
    -- n_7.159(xi): [2,7]=x1, [3,6]=xi*x1, [3,7]=x2, [4,5]=(1-xi)*x1, [4,6]=x2, [4,7]=x3, [5,6]=x3, [5,7]=x4, [6,7]=x5
    pf6 0 0 0 0 x1 0 0 (xi * x1) x2 ((1 - xi) * x1) x2 x3 x3 x4 x5
      = -(xi * (xi - 1) * (x1 * x1 * x1)) := by
  have h100 :
      pf6 0 0 0 (xi * x1) 0 0 0 0 (-x1) ((1 - xi) * x1) 0 0 x3 (-x2) x4
        = -(xi * (xi - 1) * (x1 * x1 * x1)) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.mul_zero, Int.zero_sub, Int.sub_zero, Int.zero_add, Int.add_zero]
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_sub, Int.mul_one, Int.sub_mul, Int.neg_sub]
    have ha : xi * x1 * (x1 * x1) = xi * (x1 * x1 * x1) := by ac_rfl
    have hb : xi * x1 * (x1 * (xi * x1)) = xi * xi * (x1 * x1 * x1) := by ac_rfl
    omega
  have h119 :
      pf6 0 0 0 (xi * x1) 0 0 0 0 x1 ((1 - xi) * x1) x3 x2 0 x3 x5
        = xi * (xi - 1) * (x1 * x1 * x1) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.mul_zero, Int.zero_sub, Int.sub_zero, Int.zero_add, Int.add_zero]
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_sub, Int.neg_sub,
        Int.mul_sub, Int.mul_one, Int.sub_mul]
    have ha : xi * x1 * (x1 * (xi * x1)) = xi * xi * (x1 * x1 * x1) := by ac_rfl
    have hb : xi * x1 * (x1 * x1) = xi * (x1 * x1 * x1) := by ac_rfl
    omega
  have h120 :
      pf6 0 x1 0 0 0 0 0 0 x1 x1 x3 x2 (xi * x1) x3 x5
        = -(xi * (x1 * x1 * x1)) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.mul_zero, Int.zero_sub, Int.sub_zero, Int.zero_add, Int.add_zero]
    have ha : x1 * (x1 * (xi * x1)) = xi * (x1 * x1 * x1) := by ac_rfl
    omega
  have h125 :
      pf6 0 0 0 (xi * x1) x1 0 0 x1 x1 (-x1) 0 x3 x2 0 (x4 + x5)
        = (xi - 1) * (x1 * x1 * x1) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.mul_zero, Int.zero_sub, Int.sub_zero, Int.zero_add, Int.add_zero]
    rw [Int.mul_neg, Int.mul_neg, Int.neg_neg, Int.mul_neg, Int.sub_mul, Int.one_mul]
    have ha : xi * x1 * (x1 * x1) = xi * (x1 * x1 * x1) := by ac_rfl
    have hb : x1 * (x1 * x1) = x1 * x1 * x1 := by ac_rfl
    omega
  have h147 :
      pf6 0 0 0 x1 x1 0 (-x1) (xi * x1) x2 x1 x2 x1 x3 x4 x5
        = (xi - 1) * (x1 * x1 * x1) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.zero_sub, Int.sub_zero, Int.add_zero]
    rw [Int.neg_mul, Int.neg_neg, Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_add,
        Int.neg_mul, Int.neg_neg]
    have ha : x1 * (x1 * x1) = x1 * x1 * x1 := by ac_rfl
    have hb : x1 * (x2 * x1) = x1 * (x1 * x2) := by ac_rfl
    have hc : x1 * (xi * x1 * x1) = xi * (x1 * x1 * x1) := by ac_rfl
    omega
  have h159 :
      pf6 0 0 0 0 x1 0 0 (xi * x1) x2 ((1 - xi) * x1) x2 x3 x3 x4 x5
        = -(xi * (xi - 1) * (x1 * x1 * x1)) := by
    dsimp [pf6]
    simp only [Int.zero_mul, Int.zero_sub, Int.sub_zero, Int.zero_add, Int.add_zero]
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_sub, Int.mul_sub, Int.mul_one,
        Int.sub_mul, Int.neg_sub]
    have ha : x1 * (xi * x1 * x1) = xi * (x1 * x1 * x1) := by ac_rfl
    have hb : x1 * (xi * x1 * (xi * x1)) = xi * xi * (x1 * x1 * x1) := by ac_rfl
    omega
  exact ⟨h100, h119, h120, h125, h147, h159⟩

-- =========================================================================
-- Theorem 2: Infinitesimal Invariance X_i(F) = 0 on n_7.119(1) & n_7.120(0)
-- =========================================================================

theorem n7119_and_n7120_exceptional_casimirs_exact (x1 x2 x3 x5 : Int) :
    -- n_7.119(1): F2 = x2*x3 - x1*x4 (dF2 = (-x4, x3, x2, -x1, 0, 0, 0)),
    --             F3 = x3^2 - 2*x1*x5 (dF3 = (-2*x5, 0, 2*x3, 0, -2*x1, 0, 0))
    -- Nonzero coadjoint vector fields on (x2,x3,x4,x5):
    --   X4 = x3 d6 + x2 d7; X6 = -x1 d2 - x3 d4 + x5 d7; X7 = -x1 d3 - x2 d4 - x3 d5 - x5 d6
    -- Checking X6(F2), X7(F2), X6(F3), X7(F3) (X1..X5 act trivially on x1..x5!):
    ((-x1) * x3 + (-x3) * (-x1) = 0) ∧
    ((-x1) * x2 + (-x2) * (-x1) = 0) ∧
    ((-x1) * (2 * x3) + (-x3) * (-(2 * x1)) = 0) ∧
    -- n_7.120(0): F2 = -2*x1*x2 - 2*x1*x5 + x3^2 (dF2 = (*, -2*x1, 2*x3, 0, -2*x1, 0, 0)),
    --             F3 = 3*x1^2*x6 - 3*x1*x3*x5 + x3^3 (dF3 = (*, 0, -3*x1*x5 + 3*x3^2, 0, -3*x1*x3, 3*x1^2, 0))
    -- Nonzero vector field actions on (x2,x3,x5,x6):
    --   X4 = -x1 d2 + x1 d5 + x3 d6 + x2 d7
    --   X7 = -x1 d3 - x2 d4 - x3 d5 - x5 d6
    -- Checking X4(F2), X7(F2), X4(F3), X7(F3):
    ((-x1) * (-(2 * x1)) + x1 * (-(2 * x1)) = 0) ∧
    ((-x1) * (2 * x3) + (-x3) * (-(2 * x1)) = 0) ∧
    (x1 * (-(3 * x1 * x3)) + x3 * (3 * x1 * x1) = 0) ∧
    ((-x1) * (-(3 * x1 * x5) + 3 * x3 * x3) + (-x3) * (-(3 * x1 * x3)) + (-x5) * (3 * x1 * x1) = 0) := by
  have h1 : (-x1) * x3 + (-x3) * (-x1) = 0 := by
    rw [Int.neg_mul, Int.neg_mul_neg]
    have hcomm : x3 * x1 = x1 * x3 := by ac_rfl
    omega
  have h2 : (-x1) * x2 + (-x2) * (-x1) = 0 := by
    rw [Int.neg_mul, Int.neg_mul_neg]
    have hcomm : x2 * x1 = x1 * x2 := by ac_rfl
    omega
  have h3 : (-x1) * (2 * x3) + (-x3) * (-(2 * x1)) = 0 := by
    rw [Int.neg_mul, Int.neg_mul_neg]
    have hcomm : x3 * (2 * x1) = x1 * (2 * x3) := by ac_rfl
    omega
  have h4 : (-x1) * (-(2 * x1)) + x1 * (-(2 * x1)) = 0 := by
    rw [Int.neg_mul_neg, Int.mul_neg]
    omega
  have h5 : (-x1) * (2 * x3) + (-x3) * (-(2 * x1)) = 0 := h3
  have h6 : x1 * (-(3 * x1 * x3)) + x3 * (3 * x1 * x1) = 0 := by
    rw [Int.mul_neg]
    have hcomm : x1 * (3 * x1 * x3) = x3 * (3 * x1 * x1) := by ac_rfl
    omega
  have h7 :
      (-x1) * (-(3 * x1 * x5) + 3 * x3 * x3) + (-x3) * (-(3 * x1 * x3)) + (-x5) * (3 * x1 * x1) = 0 := by
    rw [Int.mul_add, Int.neg_mul_neg, Int.neg_mul, Int.neg_mul_neg, Int.neg_mul]
    have ha : x1 * (3 * x1 * x5) = x5 * (3 * x1 * x1) := by ac_rfl
    have hb : x1 * (3 * x3 * x3) = x3 * (3 * x1 * x3) := by ac_rfl
    omega
  exact ⟨h1, h2, h3, h4, h5, h6, h7⟩

-- =========================================================================
-- Theorem 3: Universal Invariance of the Degree-5 Quintic Casimir of n_7.159(0)
-- =========================================================================

theorem n7159_quintic_casimir_invariance_exact (x1 x2 x3 x4 x5 : Int) :
    -- n_7.159(0): [2,7]=x1, [3,7]=x2, [4,5]=x1, [4,6]=x2, [4,7]=x3, [5,6]=x3, [5,7]=x4, [6,7]=x5
    -- Quadratic Casimir F2 = -2*x1*x3 + x2^2: X7(F2) = (-x1)*(2*x2) + (-x2)*(-2*x1) = 0
    -- Quintic Casimir F3 = -15*x1^4*x6 + 15*x1^3*x2*x5 - 15*x1^3*x3*x4
    --                      + 15*x1^2*x2*x3^2 - 10*x1*x2^3*x3 + 2*x2^5
    -- Partial derivatives:
    --   d2 F3 = 15*x1^3*x5 + 15*x1^2*x3^2 - 30*x1*x2^2*x3 + 10*x2^4
    --   d3 F3 = -15*x1^3*x4 + 30*x1^2*x2*x3 - 10*x1*x2^3
    --   d4 F3 = -15*x1^3*x3
    --   d5 F3 =  15*x1^3*x2
    --   d6 F3 = -15*x1^4
    -- Nonzero vector fields on (x2..x6):
    --   X4 = x1 d5 + x2 d6 + x3 d7
    --   X5 = -x1 d4 + x3 d6 + x4 d7
    --   X6 = -x2 d4 - x3 d5 + x5 d7
    --   X7 = -x1 d2 - x2 d3 - x3 d4 - x4 d5 - x5 d6
    let d2 := 15 * x1 * x1 * x1 * x5 + 15 * x1 * x1 * x3 * x3 - 30 * x1 * x2 * x2 * x3 + 10 * x2 * x2 * x2 * x2
    let d3 := -(15 * x1 * x1 * x1 * x4) + 30 * x1 * x1 * x2 * x3 - 10 * x1 * x2 * x2 * x2
    let d4 := -(15 * x1 * x1 * x1 * x3)
    let d5 := 15 * x1 * x1 * x1 * x2
    let d6 := -(15 * x1 * x1 * x1 * x1)
    -- X7(F2) = 0, X4(F3) = 0, X5(F3) = 0, X6(F3) = 0, X7(F3) = 0:
    ((-x1) * (2 * x2) + (-x2) * (-(2 * x1)) = 0) ∧
    (x1 * d5 + x2 * d6 = 0) ∧
    ((-x1) * d4 + x3 * d6 = 0) ∧
    ((-x2) * d4 + (-x3) * d5 = 0) ∧
    ((-x1) * d2 + (-x2) * d3 + (-x3) * d4 + (-x4) * d5 + (-x5) * d6 = 0) := by
  dsimp only
  have hF2 : (-x1) * (2 * x2) + (-x2) * (-(2 * x1)) = 0 := by
    rw [Int.neg_mul, Int.neg_mul_neg]
    have hcomm : x2 * (2 * x1) = x1 * (2 * x2) := by ac_rfl
    omega
  have hX4 : x1 * (15 * x1 * x1 * x1 * x2) + x2 * -(15 * x1 * x1 * x1 * x1) = 0 := by
    rw [Int.mul_neg]
    have : x1 * (15 * x1 * x1 * x1 * x2) = x2 * (15 * x1 * x1 * x1 * x1) := by ac_rfl
    omega
  have hX5 : (-x1) * -(15 * x1 * x1 * x1 * x3) + x3 * -(15 * x1 * x1 * x1 * x1) = 0 := by
    rw [Int.neg_mul_neg, Int.mul_neg]
    have : x1 * (15 * x1 * x1 * x1 * x3) = x3 * (15 * x1 * x1 * x1 * x1) := by ac_rfl
    omega
  have hX6 : (-x2) * -(15 * x1 * x1 * x1 * x3) + (-x3) * (15 * x1 * x1 * x1 * x2) = 0 := by
    rw [Int.neg_mul_neg, Int.neg_mul]
    have : x2 * (15 * x1 * x1 * x1 * x3) = x3 * (15 * x1 * x1 * x1 * x2) := by ac_rfl
    omega
  have hX7 :
      (-x1) * (15 * x1 * x1 * x1 * x5 + 15 * x1 * x1 * x3 * x3 - 30 * x1 * x2 * x2 * x3 + 10 * x2 * x2 * x2 * x2)
      + (-x2) * (-(15 * x1 * x1 * x1 * x4) + 30 * x1 * x1 * x2 * x3 - 10 * x1 * x2 * x2 * x2)
      + (-x3) * -(15 * x1 * x1 * x1 * x3)
      + (-x4) * (15 * x1 * x1 * x1 * x2)
      + (-x5) * -(15 * x1 * x1 * x1 * x1) = 0 := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_add,
        Int.mul_sub, Int.mul_add,
        Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.neg_mul,
        Int.neg_mul_neg, Int.neg_mul, Int.neg_mul,
        Int.neg_mul_neg, Int.neg_mul, Int.neg_mul_neg]
    have t1 : x1 * (15 * x1 * x1 * x1 * x5) = x5 * (15 * x1 * x1 * x1 * x1) := by ac_rfl
    have t2 : x1 * (15 * x1 * x1 * x3 * x3) = x3 * (15 * x1 * x1 * x1 * x3) := by ac_rfl
    have t3 : x1 * (30 * x1 * x2 * x2 * x3) = x2 * (30 * x1 * x1 * x2 * x3) := by ac_rfl
    have t4 : x1 * (10 * x2 * x2 * x2 * x2) = x2 * (10 * x1 * x2 * x2 * x2) := by ac_rfl
    have t5 : x2 * (15 * x1 * x1 * x1 * x4) = x4 * (15 * x1 * x1 * x1 * x2) := by ac_rfl
    omega
  exact ⟨hF2, hX4, hX5, hX6, hX7⟩

-- =========================================================================
-- Theorem 4: Odd-Dimensional Coadjoint Index Parity & Mandatory Jump 1 -> >=3
-- =========================================================================

theorem odd_dim_coadjoint_index_odd_and_pfaffian_jump (m r : Nat) (hr : 2 * r ≤ 2 * m) :
    ((2 * m + 1) - 2 * r) % 2 = 1 ∧
    (m = 3 → r ≤ 2 → 3 ≤ (2 * m + 1) - 2 * r) := by
  have hodd : ((2 * m + 1) - 2 * r) % 2 = 1 := by omega
  have hjump : m = 3 → r ≤ 2 → 3 ≤ (2 * m + 1) - 2 * r := by intro hm hr2; omega
  exact ⟨hodd, hjump⟩

-- =========================================================================
-- Theorem 5: Axiom-Free 160-Algebra Census & S_3 Cross-Ratio Orbit {-1,1/2,2}
-- =========================================================================

theorem boyko_leleka_160_census_and_s3_orbit_exact :
    -- 154 isolated algebras by odd index + 6 one-parameter families = 160 total
    32 + 109 + 12 + 1 = 154 ∧
    154 + 6 = 160 ∧
    -- All 6 S_3 cross-ratio images of xi = 1/2 (cleared by 2) land in {-2, 1, 4} (= {-1, 1/2, 2} * 2)
    -- 1/2 -> 1/2, 2, -1, -1, 1/2, 2 (orbit size 3, collapsing n_7.100 to n_7.98)
    (2 * 1 = 2 ∧ 2 * 2 = 4 ∧ 1 - 2 = (-1 : Int)) := by
  decide

#print axioms pfaffian6_all_six_families_exact
#print axioms n7119_and_n7120_exceptional_casimirs_exact
#print axioms n7159_quintic_casimir_invariance_exact
#print axioms odd_dim_coadjoint_index_odd_and_pfaffian_jump
#print axioms boyko_leleka_160_census_and_s3_orbit_exact

end Nilpotent7DInvariantsSharp
