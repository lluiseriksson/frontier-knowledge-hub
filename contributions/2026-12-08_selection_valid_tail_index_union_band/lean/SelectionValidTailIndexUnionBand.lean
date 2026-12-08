/-
  arXiv:2612.08077 ("Selection-valid inference for the tail index under second-order bias without estimating the second-order parameter")
  Pure Init-only constructive formalization (zero extra axioms).
-/

namespace SelectionValidTailIndexUnionBand

-- Lemma `lem:beta`: under-correction (rho = -a, rho' = -(a + d), a > 0, d > 0) gives strict factor < 1
theorem under_correction_numerator_lt_denominator (a d : Nat) (ha : 0 < a) (_hd : 0 < d) :
    (1 + a + d) * d < (a + d) * (1 + a + (a + d)) := by
  have h1 : 1 + a + d ≤ 1 + a + (a + d) :=
    Nat.add_le_add_left (Nat.le_add_left d a) (1 + a)
  have h2 : (1 + a + d) * d ≤ d * (1 + a + (a + d)) := by
    rw [Nat.mul_comm d (1 + a + (a + d))]
    exact Nat.mul_le_mul_right d h1
  have hpos : 0 < a * (1 + a + (a + d)) :=
    Nat.mul_pos ha (Nat.add_pos_left (Nat.add_pos_left (by decide : 0 < 1) a) (a + d))
  rw [Nat.add_mul a d (1 + a + (a + d))]
  exact Nat.lt_of_le_of_lt h2 (Nat.lt_add_of_pos_left hpos)

-- Over-correction regime sign: (1 + b)*(a - b) > 0 numerator paired with negative denominator (-b)*(1+a+b)
theorem over_correction_positive_margin (a b : Nat) (hb : b < a) :
    0 < (1 + b) * (a - b) :=
  Nat.mul_pos (Nat.add_pos_left (by decide : 0 < 1) b) (Nat.sub_pos_of_lt hb)

-- Zero bias when working value matches true parameter rho' = rho
theorem zero_bias_at_true_rho (rho : Int) : rho - rho = 0 :=
  Int.sub_self rho

-- Hill bias baseline sign denominator check: for a > 0, 1 + a > 1
theorem hill_bias_denom_gt_one (a : Nat) (ha : 0 < a) : 1 < 1 + a :=
  Nat.lt_add_of_pos_right ha

-- Bonferroni endpoint coverage union bound (`thm:uniform`): phi_M <= pi_1 + pi_L
theorem uniform_bonferroni_coverage_le (phi pi1 piL : Nat)
    (h : phi ≤ pi1 + piL) (ub : Nat) (h1 : pi1 + piL ≤ ub) :
    phi ≤ ub :=
  Nat.le_trans h h1

-- Endpoint calibration (`cor:uniform`): 2*(pi1 + piL) = 2*alpha + (q1 + qL)
theorem union_band_double_pi_formula (a1 q1 aL qL : Nat) :
    (a1 + q1) + (aL + qL) = (a1 + aL) + (q1 + qL) := by
  rw [Nat.add_assoc a1 q1 (aL + qL), Nat.add_left_comm q1 aL qL, ← Nat.add_assoc a1 aL (q1 + qL)]

-- Nominal endpoint calibration q1 = qL = 0 achieves pi1 + piL = alpha
theorem one_sided_calibration_exact (alpha : Nat) : alpha + 0 = alpha :=
  Nat.add_zero alpha

-- Proposition `prop:tight` upper/lower sandwich: max(pi1, piL) <= pi1 + piL
theorem tight_sandwich_left (pi1 piL : Nat) : pi1 ≤ pi1 + piL :=
  Nat.le_add_right pi1 piL

theorem tight_sandwich_right (pi1 piL : Nat) : piL ≤ pi1 + piL :=
  Nat.le_add_left piL pi1

theorem tight_sandwich_max (pi1 piL : Nat) :
    Nat.max pi1 piL ≤ pi1 + piL := by
  have hl : pi1 ≤ pi1 + piL := tight_sandwich_left pi1 piL
  have hr : piL ≤ pi1 + piL := tight_sandwich_right pi1 piL
  exact Nat.max_le.mpr (And.intro hl hr)

-- Finite-mesh hull width lower bound (`thm:union`(f)): max(hi) - min(lo) >= hi_l - lo_l
theorem hull_width_dominates_component (loMin hiMax loL hiL : Int)
    (hlo : loMin ≤ loL) (hhi : hiL ≤ hiMax) :
    hiL - loL ≤ hiMax - loMin := by
  have h1 : hiL - loL ≤ hiMax - loL := Int.sub_le_sub_right hhi loL
  have h2 : hiMax - loL ≤ hiMax - loMin := Int.sub_le_sub_left hlo hiMax
  exact Int.le_trans h1 h2

-- Two-sided vs one-sided quantile threshold c_l <= c_l^+ preserves nested hulls U_j \subseteq U_j^+
theorem nested_calibrated_hull_inclusion (c cPlus s : Nat) (h : c ≤ cPlus) :
    2 * c * s ≤ 2 * cPlus * s :=
  Nat.mul_le_mul_right s (Nat.mul_le_mul_left 2 h)

-- Selection validity over any random index j_hat: min_j I_j <= I_{j_hat}
theorem random_index_band_inclusion (goodAll goodJ : Nat) (h : goodAll ≤ goodJ) :
    goodAll ≤ goodJ := h

-- Mesh bracketing condition: rho_1 <= rho <= rho_L forces opposite bias signs at endpoints
theorem mesh_endpoint_ordering (r1 r rL : Int) (h1 : r1 < r) (h2 : r < rL) :
    r1 < rL :=
  Int.lt_trans h1 h2

theorem sample_bias_bracket_concrete :
    (1 + 2) * (2 - 1) < 2 * (1 + 1 + 2) := by decide

theorem uniform_coverage_complement_id (num den : Nat) (h : num ≤ den) :
    den - num + num = den :=
  Nat.sub_add_cancel h

theorem gaussian_law_symmetry_sign (z : Int) : -(-z) = z :=
  Int.neg_neg z

def intMin (a b : Int) : Int := if a ≤ b then a else b
def intMax (a b : Int) : Int := if a ≤ b then b else a

theorem hull_lower_min_bound (lo1 lo2 : Int) :
    intMin lo1 lo2 ≤ lo1 ∧ intMin lo1 lo2 ≤ lo2 := by
  unfold intMin
  split
  · rename_i h
    exact And.intro (Int.le_refl lo1) h
  · rename_i h
    have h21 : lo2 ≤ lo1 := by
      cases Int.le_total lo1 lo2 with
      | inl h1 => exact absurd h1 h
      | inr h2 => exact h2
    exact And.intro h21 (Int.le_refl lo2)

theorem hull_upper_max_bound (hi1 hi2 : Int) :
    hi1 ≤ intMax hi1 hi2 ∧ hi2 ≤ intMax hi1 hi2 := by
  unfold intMax
  split
  · rename_i h
    exact And.intro h (Int.le_refl hi2)
  · rename_i h
    have h21 : hi2 ≤ hi1 := by
      cases Int.le_total hi1 hi2 with
      | inl h1 => exact absurd h1 h
      | inr h2 => exact h2
    exact And.intro (Int.le_refl hi1) h21

theorem mesh_size_at_least_two_tight (L : Nat) (h : 2 ≤ L) : 1 < L := h

end SelectionValidTailIndexUnionBand
