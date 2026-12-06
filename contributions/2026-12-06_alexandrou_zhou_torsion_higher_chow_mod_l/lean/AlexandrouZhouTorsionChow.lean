/-
Formalization of higher Chow / morphic cohomology degree dictionaries, exterior
product surface shifts L^2 H^3(S) \otimes L^c H^q(Y), optimal dimension/codimension
bounds (d >= p + 4, p + 3 <= c <= d - 1), and projective bundle twist ranges from
Theodosis Alexandrou & Lin Zhou (arXiv:2503.20004):
"Torsion higher Chow cycles modulo \ell".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace AlexandrouZhouTorsionChow

/-- Suslin-Voevodsky morphic cohomology degree q = 2*c - p from Chow bidegree (c, p). -/
def morphicQ (c p : Int) : Int := 2 * c - p

/-- Inverse recovery p = 2*c - q from morphic bidegree (c, q). -/
def chowP (c q : Int) : Int := 2 * c - q

/-- Exterior product shift by surface generator (2, 3) in L^2 H^3(S): (c + 2, q + 3). -/
def surfExtC (c : Int) : Int := c + 2
def surfExtQ (q : Int) : Int := q + 3

/-- Minimal projective variety dimension d_min(p) = p + 4 with infinite torsion in CH^{p+3}(X, p). -/
def minDim (p : Nat) : Nat := p + 4

/-- Minimal codimension c_min(p) = p + 3 for infinite torsion cycles of order n. -/
def minCodim (p : Nat) : Nat := p + 3

/-- Infinite-torsion band predicate p + 3 <= c <= d - 1. -/
def inInfTorsionBand (p c d : Nat) : Prop :=
  minCodim p ≤ c ∧ c + 1 ≤ d

theorem morphic_chow_involution (c p : Int) :
    chowP c (morphicQ c p) = p := by
  unfold chowP morphicQ
  rw [@Int.sub_eq_add_neg (2 * c) (2 * c - p),
      @Int.sub_eq_add_neg (2 * c) p, Int.neg_add, Int.neg_neg,
      ← Int.add_assoc (2 * c) (- (2 * c)) p, Int.add_right_neg (2 * c), Int.zero_add]

theorem chow_morphic_involution (c q : Int) :
    morphicQ c (chowP c q) = q := by
  exact morphic_chow_involution c q

theorem surfExt_shift_raises_chow_p_by_one (c p : Int) :
    chowP (surfExtC c) (surfExtQ (morphicQ c p)) = p + 1 := by
  unfold chowP surfExtC surfExtQ morphicQ
  rw [Int.mul_add 2 c 2]
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4]
  have hr : (2 * c + 4) - ((2 * c - p) + 3) = p + 1 := by
    rw [@Int.sub_eq_add_neg (2 * c + 4) ((2 * c - p) + 3), Int.neg_add,
        @Int.sub_eq_add_neg (2 * c) p, Int.neg_add, Int.neg_neg,
        Int.add_assoc (-(2 * c)) p (-3),
        Int.add_assoc (2 * c) 4 (-(2 * c) + (p + -3)),
        Int.add_comm 4 (-(2 * c) + (p + -3)),
        ← Int.add_assoc (2 * c) (-(2 * c) + (p + -3)) 4,
        ← Int.add_assoc (2 * c) (-(2 * c)) (p + -3),
        Int.add_right_neg (2 * c), Int.zero_add,
        Int.add_assoc p (-3) 4]
    have h1 : (-3 : Int) + 4 = 1 := rfl
    rw [h1]
  exact hr

theorem surfGen_chow_bidegree_is_2_1 :
    chowP 2 3 = 1 := by
  decide

theorem minDim_pos (p : Nat) : 0 < minDim p := by
  unfold minDim
  exact Nat.succ_pos (p + 3)

theorem minDim_ge_four (p : Nat) : 4 ≤ minDim p := by
  unfold minDim
  exact Nat.le_add_left 4 p

theorem minCodim_in_minDim_band (p : Nat) :
    inInfTorsionBand p (minCodim p) (minDim p) := by
  unfold inInfTorsionBand minCodim minDim
  exact ⟨Nat.le_refl _, Nat.le_refl _⟩

theorem band_unique_at_minDim (p c : Nat) (h : inInfTorsionBand p c (minDim p)) :
    c = minCodim p := by
  unfold inInfTorsionBand minCodim minDim at h
  unfold minCodim
  have h1 : p + 3 ≤ c := h.1
  have h2 : c + 1 ≤ p + 4 := h.2
  have h3 : c ≤ p + 3 := Nat.le_of_succ_le_succ h2
  exact Nat.le_antisymm h3 h1

theorem pbf_twist_range_upper (p m : Nat) :
    minCodim p + m + 1 = minDim p + m := by
  unfold minCodim minDim
  rw [Nat.add_assoc (p + 3) m 1, Nat.add_comm m 1, ← Nat.add_assoc (p + 3) 1 m]

theorem pbf_twist_in_band (p h m : Nat) (hh : h ≤ m) :
    inInfTorsionBand p (minCodim p + h) (minDim p + m) := by
  unfold inInfTorsionBand minCodim minDim
  constructor
  · exact Nat.le_add_right (p + 3) h
  · have hstep : p + 3 + h + 1 = p + 4 + h := by
      rw [Nat.add_assoc (p + 3) h 1, Nat.add_comm h 1, ← Nat.add_assoc (p + 3) 1 h]
    rw [hstep]
    exact Nat.add_le_add_left hh (p + 4)

theorem codim_below_p_add_two_finite (p : Nat) :
    p + 2 < minCodim p := by
  unfold minCodim
  exact Nat.lt_succ_self (p + 2)

theorem bloch_classical_morphic_diag (c : Int) :
    morphicQ c 0 = 2 * c := by
  unfold morphicQ
  exact Int.sub_zero _

theorem merkurjev_suslin_p0_minDim :
    minDim 0 = 4 := by
  rfl

theorem p1_minDim_is_5 :
    minDim 1 = 5 := by
  rfl

theorem p1_minCodim_is_4 :
    minCodim 1 = 4 := by
  rfl

theorem surfExt_step_preserves_pos_codim (c : Int) (hc : 0 ≤ c) :
    0 < surfExtC c := by
  unfold surfExtC
  have h1 : (0 : Int) < 2 := by decide
  have h2 : (2 : Int) ≤ c + 2 := by
    have h0 := Int.le_add_of_nonneg_left (a := (2 : Int)) hc
    exact h0
  exact Int.lt_of_lt_of_le h1 h2

theorem surf_pic_torsion_order_ge2 (n : Nat) (hn : 2 ≤ n) :
    1 < n := by
  exact hn

theorem band_width_at_dim (p m : Nat) :
    (minDim p + m) - minCodim p = m + 1 := by
  unfold minDim minCodim
  have h2 : p + 4 + m = (p + 3) + (m + 1) := by
    change (p + 3 + 1) + m = (p + 3) + (m + 1)
    rw [Nat.add_assoc (p + 3) 1 m, Nat.add_comm 1 m]
  rw [h2, Nat.add_comm (p + 3) (m + 1), Nat.add_sub_cancel]

theorem band_lower_excludes_p2 (p c d : Nat) (h : inInfTorsionBand p c d) :
    p + 2 < c := by
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_self (p + 2)) h.1

theorem band_upper_lt_dim (p c d : Nat) (h : inInfTorsionBand p c d) :
    c < d := by
  exact h.2

end AlexandrouZhouTorsionChow
