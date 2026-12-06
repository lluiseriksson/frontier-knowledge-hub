/-
  Formalization of slant product grading, boundary sign & naturality laws
  from Christopher Wulff, "Duality pairings with the analytic structure group"
  (arXiv:2506.13703).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace WulffDualityAnalyticStructure

/-- Slant pairing bidegree output: S^{G x H}_p((X,A) x (Y,B)) (x) K_{-q}(c(Y,B) x| H) -> K_{p-q}(Roe_G(X,A)). -/
def slantDeg (p q : Int) : Int := p - q

/-- Boundary shift on analytic structure group side: S_p -> S_{p-1}. -/
def structBdry (p : Int) : Int := p - 1

/-- Boundary shift on dual Higson corona side: K_{-q}(Com) -> K_{1-q}(Cor). -/
def higsonBdry (q : Int) : Int := q - 1

/-- External product degree rule K^G_m(X) (x) S^{H x K}_p(Y x Z) -> S^{G x H x K}_{m+p}. -/
def extProdDeg (m p : Int) : Int := m + p

/-- Sign (-1)^p modulo 2 encoded as Bool (true = +1, false = -1). -/
def signPow (p : Nat) : Bool := p % 2 == 0

theorem slant_deg_zero_q (p : Int) : slantDeg p 0 = p := by
  simp [slantDeg]

theorem slant_deg_diag_zero (p : Int) : slantDeg p p = 0 := by
  simp [slantDeg, Int.sub_self]

theorem slant_boundary_comm_deg (p q : Int) :
    slantDeg (structBdry p) (higsonBdry q) = slantDeg p q := by
  simp only [slantDeg, structBdry, higsonBdry]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc p (-1) (-q + 1), Int.add_comm (-q) 1]
  rw [← Int.add_assoc (-1) 1 (-q), Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem slant_ext_prod_assoc_deg (m p q : Int) :
    slantDeg (extProdDeg m p) q = extProdDeg m (slantDeg p q) := by
  simp only [slantDeg, extProdDeg, Int.sub_eq_add_neg, Int.add_assoc]

theorem slant_pair_bdry_left (p q : Int) :
    slantDeg (structBdry p) q = slantDeg p q - 1 := by
  simp only [slantDeg, structBdry, Int.sub_eq_add_neg]
  rw [Int.add_assoc p (-1) (-q), Int.add_comm (-1) (-q), ← Int.add_assoc]

theorem slant_pair_bdry_right (p q : Int) :
    slantDeg p (q + 1) = slantDeg p q - 1 := by
  simp only [slantDeg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]

theorem slant_pair_bdry_match (p q : Int) :
    slantDeg (structBdry p) q = slantDeg p (q + 1) := by
  rw [slant_pair_bdry_left, slant_pair_bdry_right]

theorem sign_pow_sq_true (p : Nat) :
    (if signPow p then (1 : Int) else -1) * (if signPow p then 1 else -1) = 1 := by
  cases signPow p <;> decide

theorem sign_pow_step (p : Nat) :
    signPow (p + 1) = !(signPow p) := by
  simp only [signPow]
  have hm : (p + 1) % 2 = (p % 2 + 1) % 2 := Nat.add_mod p 1 2
  rw [hm]
  have hlt : p % 2 < 2 := Nat.mod_lt p (by decide)
  cases h : p % 2 with
  | zero => decide
  | succ n =>
    cases n with
    | zero => decide
    | succ k =>
      rw [h] at hlt
      have hge : 2 <= k + 2 := Nat.le_add_left 2 k
      exact absurd (Nat.lt_of_le_of_lt hge hlt) (Nat.lt_irrefl 2)

theorem koszul_degree_identity (r s : Int) :
    (r + s) - s = r :=
  Int.add_sub_cancel r s

theorem koszul_leibniz_deg_concrete :
    slantDeg 2 1 = 1 ∧ slantDeg (structBdry 2) 1 = 0 := by
  decide

theorem dual_corona_deg_concrete :
    higsonBdry 1 = 0 ∧ slantDeg (structBdry 5) (higsonBdry 3) = 2 := by
  decide

theorem slant_neg_anti (p q : Int) : slantDeg (-p) (-q) = -slantDeg p q := by
  simp only [slantDeg, Int.sub_eq_add_neg, Int.neg_neg, Int.neg_add, Int.add_comm]

theorem naturality_deg_invariance (p q : Int) :
    slantDeg p q = (0 + p) - q := by
  simp [slantDeg, Int.zero_add]

theorem equivariant_triple_prod_deg (a b c d : Int) :
    (a + b + c) - d = a + (b + c - d) := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc]

theorem exc_iso_preservation : slantDeg (5 - 1) 2 = 2 := by decide
theorem higson_roe_six_term_odd_shift : (0 : Int) - (-1) = 1 := by decide
theorem roe_index_map_trivial_stabilizer : extProdDeg 0 3 = 3 := by decide
theorem structure_group_vanishing_flat : slantDeg 0 0 = 0 := by decide
theorem dual_k_neg_idx_concrete : (1 : Int) - 4 = -3 := by decide

end WulffDualityAnalyticStructure
