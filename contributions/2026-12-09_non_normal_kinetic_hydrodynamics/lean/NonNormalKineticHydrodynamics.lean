-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace NonNormalKineticHydrodynamics

def doubleSymPart (s12 s21 : Int) : Int := s12 + s21

def doubleSkewPart (s12 s21 : Int) : Int := s12 - s21

theorem herm_anti_decomposition (s12 s21 : Int) :
    doubleSymPart s12 s21 + doubleSkewPart s12 s21 = 2 * s12 := by
  unfold doubleSymPart doubleSkewPart
  have h1 : s12 - s21 = s12 + -s21 := Int.sub_eq_add_neg
  rw [h1, Int.add_assoc s12 s21 (s12 + -s21), Int.add_left_comm s21 s12 (-s21),
    Int.add_right_neg s21, Int.add_zero, ← Int.two_mul s12]

theorem sym_part_symmetric (s12 s21 : Int) :
    doubleSymPart s12 s21 = doubleSymPart s21 s12 :=
  Int.add_comm s12 s21

theorem skew_part_antisymmetric (s12 s21 : Int) :
    doubleSkewPart s12 s21 = -(doubleSkewPart s21 s12) := by
  unfold doubleSkewPart
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem skew_quadratic_form_vanishes (x y k : Int) :
    x * (k * y) + y * ((-k) * x) = 0 := by
  rw [Int.neg_mul, Int.mul_neg, Int.mul_comm y (k * x), Int.mul_assoc k x y,
    Int.mul_comm x (k * y), Int.mul_assoc k y x, Int.mul_comm y x]
  exact Int.add_right_neg (k * (x * y))

def quadForm2 (a b c x y : Int) : Int :=
  a * x * x + (b + c) * x * y + c * y * y

def diagNonNormalQuad (d1 d2 k x y : Int) : Int :=
  d1 * x * x + (k + -k) * x * y + d2 * y * y

theorem free_energy_nonnormal_decoupling (d1 d2 k x y : Int) :
    diagNonNormalQuad d1 d2 k x y = d1 * x * x + d2 * y * y := by
  unfold diagNonNormalQuad
  rw [Int.add_right_neg, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem free_energy_dissipation_nonneg (d1 d2 k x y : Int)
    (hd1 : 0 <= d1) (hd2 : 0 <= d2) :
    0 <= diagNonNormalQuad d1 d2 k x y := by
  rw [free_energy_nonnormal_decoupling]
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  have h1 : 0 <= d1 * (x * x) := Int.mul_nonneg hd1 (sq_nonneg x)
  have h2 : 0 <= d2 * (y * y) := Int.mul_nonneg hd2 (sq_nonneg y)
  rw [Int.mul_assoc d1 x x, Int.mul_assoc d2 y y]
  exact Int.add_nonneg h1 h2

def mat2Det (a b c d : Int) : Int := a * d - b * c

theorem skew_offdiag_boosts_det (d1 d2 k : Int) :
    mat2Det d1 k (-k) d2 = d1 * d2 + k * k := by
  unfold mat2Det
  rw [Int.mul_neg, Int.sub_eq_add_neg, Int.neg_neg]

theorem skew_det_strictly_pos (d1 d2 k : Int) (hd1 : 0 <= d1) (hd2 : 0 <= d2) (hk : 0 < k) :
    0 < mat2Det d1 k (-k) d2 := by
  rw [skew_offdiag_boosts_det]
  have hp : 0 < k * k := Int.mul_pos hk hk
  have hz : 0 <= d1 * d2 := Int.mul_nonneg hd1 hd2
  have hadd := Int.add_lt_add_left hp (d1 * d2)
  rw [Int.add_zero] at hadd
  exact Int.lt_of_le_of_lt hz hadd

def memoryScalar (c0 s0 : Int) : Int := c0 * c0 * s0

theorem green_denom_factorization (s k2 m : Int) :
    s + k2 * m - k2 * m = s := by
  exact Int.add_sub_cancel s (k2 * m)

theorem non_hydro_gap_pos (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 + d2 := Int.add_pos h1 h2

def trace2 (a d : Int) : Int := a + d

theorem trace_preserves_under_skew (a d b : Int) :
    trace2 a d = (a + b) + (d - b) := by
  unfold trace2
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (d + -b), Int.add_comm d (-b),
    ← Int.add_assoc b (-b) d, Int.add_right_neg, Int.zero_add]

theorem dissipation_monotone_in_diag (d1 d1p d2 x y : Int)
    (h : d1 <= d1p) :
    diagNonNormalQuad d1 d2 0 x y <= diagNonNormalQuad d1p d2 0 x y := by
  rw [free_energy_nonnormal_decoupling, free_energy_nonnormal_decoupling]
  have sq_nonneg : ∀ t : Int, 0 <= t * t := by
    intro t
    cases Int.le_total 0 t with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -t := Int.neg_nonneg_of_nonpos h
        have hsq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
        rw [← hsq]
        exact Int.mul_nonneg hn hn
  have hm : d1 * (x * x) <= d1p * (x * x) := Int.mul_le_mul_of_nonneg_right h (sq_nonneg x)
  rw [← Int.mul_assoc d1 x x, ← Int.mul_assoc d1p x x] at hm
  exact Int.add_le_add_right hm (d2 * y * y)

theorem antisym_transpose_neg (k : Int) : -(-k) = k := Int.neg_neg k

theorem flux_divergence_conservation (e1 e2 d : Int) :
    (e1 - e2 + d) - d = e1 - e2 :=
  Int.add_sub_cancel (e1 - e2) d

def jordanBoundExponent (n : Int) : Int := n - 1

theorem jordan_exponent_nonneg (n : Int) (hn : 1 <= n) :
    0 <= jordanBoundExponent n := Int.sub_nonneg.mpr hn

theorem diffusion_constant_nonneg (chi2 sigInv : Int) (hc : 0 <= chi2) (hs : 0 <= sigInv) :
    0 <= chi2 * sigInv := Int.mul_nonneg hc hs

theorem second_moment_quadratic_step (t m : Int) (ht : 0 <= t) (hm : 0 <= m) :
    0 <= 2 * t * m :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) ht) hm

theorem skew_part_diagonal_vanishes (s : Int) :
    doubleSkewPart s s = 0 := by
  unfold doubleSkewPart
  exact Int.sub_self s

theorem trace_additive (a1 d1 a2 d2 : Int) :
    trace2 (a1 + a2) (d1 + d2) = trace2 a1 d1 + trace2 a2 d2 := by
  unfold trace2
  simp only [Int.add_assoc, Int.add_left_comm]

theorem concrete_nonnormal_2x2_check :
    mat2Det 2 5 (-5) 3 = 31 ∧ diagNonNormalQuad 2 3 5 2 3 = 35 := by
  decide

end NonNormalKineticHydrodynamics
