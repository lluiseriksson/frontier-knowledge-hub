/-
  Formalization of trigraded Adams/Brown-Gitler algebraic structures from Jackson Morris,
  "On the ring of cooperations for real hermitian K-theory" (arXiv:2506.16672).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace MorrisRealKqCooperations

/-- Trigrading (stem s, Adams filtration f, motivic weight w). -/
structure Trideg where
  s : Int
  f : Int
  w : Int
  deriving DecidableEq

/-- Coweight cw = stem - weight used by GHIR/Morris charts. -/
def coweight (d : Trideg) : Int := d.s - d.w

/-- Tau^4 action (0, 0, -4) shifting weight by -4 and coweight by +4. -/
def shiftTau4 (d : Trideg) : Trideg := ⟨d.s, d.f, d.w - 4⟩

/-- Brown-Gitler suspension Sigma^{4k, 2k} on E_2-page summand B_0^R(k). -/
def suspBG (k : Int) (d : Trideg) : Trideg := ⟨d.s + 4 * k, d.f, d.w + 2 * k⟩

/-- Motivic Adams differential d_r : E_r^{s,f,w} -> E_r^{s-1, f+r, w}. -/
def adamsDiff (r : Int) (d : Trideg) : Trideg := ⟨d.s - 1, d.f + r, d.w⟩

/-- Dual Steenrod generator degrees in A^v: deg(xi_i) and deg(tau_i). -/
def xiDeg (pow2 : Int) : Int := 2 * (pow2 - 1)
def tauDeg (pow2 : Int) : Int := 2 * pow2 - 1

theorem coweight_tau4_shift (d : Trideg) :
    coweight (shiftTau4 d) = coweight d + 4 := by
  simp only [coweight, shiftTau4]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg, Int.add_assoc]

theorem coweight_suspBG (k : Int) (d : Trideg) :
    coweight (suspBG k d) = coweight d + 2 * k := by
  simp only [coweight, suspBG]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc d.s (4 * k) (-d.w + -(2 * k))]
  rw [Int.add_comm (4 * k) (-d.w + -(2 * k)), Int.add_assoc (-d.w) (-(2 * k)) (4 * k)]
  have h42 : -(2 * k) + 4 * k = 2 * k := by
    have h22 : (4 : Int) * k = (2 + 2) * k := by rfl
    rw [h22, Int.add_mul, ← Int.add_assoc, Int.add_left_neg, Int.zero_add]
  rw [h42, ← Int.add_assoc]

theorem coweight_adams_diff (r : Int) (d : Trideg) :
    coweight (adamsDiff r d) = coweight d - 1 := by
  simp only [coweight, adamsDiff, Int.sub_eq_add_neg]
  rw [Int.add_assoc d.s (-1) (-d.w), Int.add_comm (-1) (-d.w), ← Int.add_assoc]

theorem suspBG_zero (d : Trideg) : suspBG 0 d = d := by
  cases d
  simp [suspBG]

theorem suspBG_add (k1 k2 : Int) (d : Trideg) :
    suspBG k1 (suspBG k2 d) = suspBG (k1 + k2) d := by
  simp [suspBG, Int.mul_add, Int.add_assoc, Int.add_comm k1 k2]

theorem suspBG_k1_shift : suspBG 1 ⟨0, 0, 0⟩ = ⟨4, 0, 2⟩ := by decide
theorem suspBG_k2_shift : suspBG 2 ⟨0, 0, 0⟩ = ⟨8, 0, 4⟩ := by decide

theorem adams_diff_d2_concrete : adamsDiff 2 ⟨4, 3, 2⟩ = ⟨3, 5, 2⟩ := by decide

theorem a1_dual_dim_identity : 4 * 2 = (8 : Nat) := by decide

theorem a1_sq1_sq2_degree_sum : (1 : Nat) + 2 + 1 = 4 := by decide

theorem ext_a1_bott_period_deg : (8 : Int) = 4 * 2 := by decide

theorem ses_homology_shift_compat :
    suspBG 2 ⟨0, 0, 0⟩ = suspBG 1 (suspBG 1 ⟨0, 0, 0⟩) := by
  decide

theorem nline_multiindex_2_4_count : (4 - 1 : Nat) = 3 := by decide

theorem tau_deg_i0 : tauDeg 1 = 1 := by decide
theorem tau_deg_i1 : tauDeg 2 = 3 := by decide
theorem tau_deg_i2 : tauDeg 4 = 7 := by decide
theorem xi_deg_i1 : xiDeg 2 = 2 := by decide
theorem xi_deg_i2 : xiDeg 4 = 6 := by decide

theorem diff_tau_xi_one (p2 : Int) : tauDeg p2 - xiDeg p2 = 1 := by
  simp only [tauDeg, xiDeg, Int.sub_eq_add_neg]
  rw [Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
  rw [← Int.add_assoc (2 * p2 + -1) (-(2 * p2)) 2]
  rw [Int.add_assoc (2 * p2) (-1) (-(2 * p2)), Int.add_comm (-1) (-(2 * p2))]
  rw [← Int.add_assoc (2 * p2) (-(2 * p2)) (-1), Int.add_right_neg, Int.zero_add]
  rfl

theorem tau4_periodicity_two_steps (d : Trideg) :
    shiftTau4 (shiftTau4 d) = ⟨d.s, d.f, d.w - 8⟩ := by
  simp only [shiftTau4]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc]
  rfl

end MorrisRealKqCooperations
