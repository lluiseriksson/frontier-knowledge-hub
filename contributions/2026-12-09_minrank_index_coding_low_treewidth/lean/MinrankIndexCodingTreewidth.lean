-- MinrankIndexCodingTreewidth.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09939

namespace MinrankIndexCodingTreewidth

def sepRankFormula (rkA1 rkA2 b dimR0 dimKR : Int) : Int :=
  rkA1 + rkA2 + b + dimR0 - dimKR

def enumPoly2 (c1 c2 z : Int) : Int := c1 * z + c2 * (z * z)

def enumProdTerm (c1 d1 c2 d2 : Int) : Int := c1 * d2 + c2 * d1

def minrankAdd (m1 m2 : Int) : Int := m1 + m2

def indexSandwich (alpha mr chiBar : Int) : Prop :=
  alpha <= mr ∧ mr <= chiBar

theorem sepRankFormula_no_null_space (rkA1 rkA2 b : Int) :
    sepRankFormula rkA1 rkA2 b 0 0 = rkA1 + rkA2 + b := by
  dsimp [sepRankFormula]
  rw [Int.add_zero, Int.sub_zero]

theorem sepRankFormula_monotone_a1 (r1 r2 rkA2 b dimR0 dimKR : Int) (h : r1 <= r2) :
    sepRankFormula r1 rkA2 b dimR0 dimKR <= sepRankFormula r2 rkA2 b dimR0 dimKR := by
  dsimp [sepRankFormula]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right h rkA2) b) dimR0) (-dimKR)

theorem sepRankFormula_antitone_kr (rkA1 rkA2 b dimR0 k1 k2 : Int) (h : k1 <= k2) :
    sepRankFormula rkA1 rkA2 b dimR0 k2 <= sepRankFormula rkA1 rkA2 b dimR0 k1 := by
  dsimp [sepRankFormula]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) _

theorem sepRankFormula_symm_blocks (rkA1 rkA2 b dimR0 dimKR : Int) :
    sepRankFormula rkA2 rkA1 b dimR0 dimKR = sepRankFormula rkA1 rkA2 b dimR0 dimKR := by
  dsimp [sepRankFormula]
  rw [Int.add_comm rkA2 rkA1]

theorem enumPoly2_mul_identity (a1 a2 b1 b2 z : Int) :
    enumPoly2 a1 a2 z * enumPoly2 b1 b2 z =
      a1 * b1 * (z * z) + (a1 * b2 + a2 * b1) * (z * z * z) + a2 * b2 * (z * z * z * z) := by
  dsimp [enumPoly2]
  simp only [Int.add_mul, Int.mul_add]
  have hm1 : a1 * z * (b1 * z) = a1 * b1 * (z * z) := by ac_rfl
  have hm2 : a1 * z * (b2 * (z * z)) = a1 * b2 * (z * z * z) := by ac_rfl
  have hm3 : a2 * (z * z) * (b1 * z) = a2 * b1 * (z * z * z) := by ac_rfl
  have hm4 : a2 * (z * z) * (b2 * (z * z)) = a2 * b2 * (z * z * z * z) := by ac_rfl
  rw [hm1, hm2, hm3, hm4]
  ac_rfl

theorem minrankAdd_zero_left (m : Int) : minrankAdd 0 m = m :=
  Int.zero_add m

theorem enumPoly2_at_zero_eval (c1 c2 : Int) :
    enumPoly2 c1 c2 0 = 0 := by
  dsimp [enumPoly2]
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem k2_sq_enum_coeffs_match :
    (1 : Int) * 1 = 1 ∧ (1 * 3 + 3 * 1 : Int) = 6 ∧ (3 * 3 : Int) = 9 := by
  exact ⟨rfl, rfl, rfl⟩

theorem k2_enum_at_one : enumPoly2 1 3 1 = 4 := rfl

theorem k2_enum_sq_at_one : enumPoly2 1 3 1 * enumPoly2 1 3 1 = 16 := rfl

theorem minrankAdd_comm (m1 m2 : Int) :
    minrankAdd m1 m2 = minrankAdd m2 m1 :=
  Int.add_comm m1 m2

theorem minrankAdd_assoc (m1 m2 m3 : Int) :
    minrankAdd (minrankAdd m1 m2) m3 = minrankAdd m1 (minrankAdd m2 m3) :=
  Int.add_assoc m1 m2 m3

theorem minrankAdd_monotone (a1 b1 a2 b2 : Int) (h1 : a1 <= a2) (h2 : b1 <= b2) :
    minrankAdd a1 b1 <= minrankAdd a2 b2 :=
  Int.add_le_add h1 h2

theorem indexSandwich_trans (alpha mr chiBar : Int) (h : indexSandwich alpha mr chiBar) :
    alpha <= chiBar :=
  Int.le_trans h.1 h.2

theorem indexSandwich_complete_graph (n : Int) (h1 : 1 <= n) :
    indexSandwich 1 1 n :=
  ⟨Int.le_refl 1, h1⟩

theorem indexSandwich_edgeless (n : Int) :
    indexSandwich n n n :=
  ⟨Int.le_refl n, Int.le_refl n⟩

theorem join_relation_dim_bound (d1 d2 k : Int) (hk : k <= d1 + d2) :
    0 <= d1 + d2 - k :=
  Int.sub_nonneg.mpr hk

theorem block_schur_rank_example_5 : sepRankFormula 2 2 1 0 0 = 5 := rfl

theorem sep_bound_b_nonneg (b : Int) (hb : 0 <= b) :
    0 <= sepRankFormula 0 0 b 0 0 := by
  rw [sepRankFormula_no_null_space, Int.zero_add, Int.zero_add]
  exact hb

theorem minrank_gap_nonneg (alpha chiBar : Int) (h : alpha <= chiBar) :
    0 <= chiBar - alpha :=
  Int.sub_nonneg.mpr h

end MinrankIndexCodingTreewidth
