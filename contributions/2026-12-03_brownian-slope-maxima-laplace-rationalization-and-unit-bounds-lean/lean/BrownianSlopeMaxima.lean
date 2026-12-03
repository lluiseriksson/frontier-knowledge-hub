/-
  Brownian Motion Local Maxima Slope-Laplace Transform:
  Exact Rationalization, (mu, nu)-Symmetry & Sharp (0, 1) Interval Bounds

  Original paper: Christophe Leuridan (arXiv:2612.02059)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace BrownianSlopeMaxima

/-- Helper: difference of squares `(u - v) * (u + v) = u^2 - v^2`. -/
private theorem diff_sq (u v : Int) : (u - v) * (u + v) = u * u - v * v := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add]
  have hvu : v * u = u * v := Int.mul_comm v u
  rw [hvu]
  omega

/-- Helper: from `a^2 = m^2 + 2*beta` with `0 < a` and `0 < beta`, we get `0 < a - m` and `0 < a + m`. -/
private theorem root_dominates (a m beta : Int) (ha_pos : 0 < a) (hbeta : 0 < beta)
    (ha : a * a = m * m + 2 * beta) : 0 < a - m ∧ 0 < a + m := by
  have hprod : (a - m) * (a + m) = 2 * beta := by
    rw [diff_sq, ha]
    omega
  have hprod_pos : 0 < (a - m) * (a + m) := by omega
  have h1 : 0 < a - m := by
    by_cases hle : a - m ≤ 0
    · have hsum_pos : 0 < a + m := by omega
      have hnonpos : (a - m) * (a + m) ≤ 0 := by
        have hneg : 0 ≤ -(a - m) := by omega
        have hnn := Int.mul_nonneg hneg (by omega : 0 ≤ a + m)
        rw [Int.neg_mul] at hnn
        omega
      omega
    · omega
  have h2 : 0 < a + m := by
    by_cases hle : a + m ≤ 0
    · have hnonpos : (a - m) * (a + m) ≤ 0 := by
        have hneg : 0 ≤ -(a + m) := by omega
        have hnn := Int.mul_nonneg (by omega : 0 ≤ a - m) hneg
        rw [Int.mul_neg] at hnn
        omega
      omega
    · omega
  exact ⟨h1, h2⟩

/-- **Theorem 1 (Exact Rationalization & `(mu, nu)`-Symmetry):**
    Under `a^2 = mu^2 + 2*beta` and `b^2 = nu^2 + 2*beta`, the two forms of the
    Laplace-transform expression `1 - (a - mu) / (nu + b)` and
    `1 - (a - mu) * (b - nu) / (2 * beta)` agree identically after clearing denominators,
    and `(a - mu) * (a + mu) = 2 * beta = (b - nu) * (b + nu)`. -/
theorem laplace_rationalization_symmetry (a b mu nu beta : Int)
    (ha : a * a = mu * mu + 2 * beta) (hb : b * b = nu * nu + 2 * beta) :
    ((nu + b) - (a - mu)) * (2 * beta) = (2 * beta - (a - mu) * (b - nu)) * (nu + b) ∧
    (a - mu) * (a + mu) = (b - nu) * (b + nu) := by
  have hbm : (b - nu) * (nu + b) = 2 * beta := by
    have hcomm : nu + b = b + nu := Int.add_comm nu b
    rw [hcomm, diff_sq, hb]
    omega
  have ham : (a - mu) * (a + mu) = 2 * beta := by
    rw [diff_sq, ha]
    omega
  have hbn : (b - nu) * (b + nu) = 2 * beta := by
    rw [diff_sq, hb]
    omega
  constructor
  · rw [Int.sub_mul (nu + b) (a - mu) (2 * beta),
        Int.sub_mul (2 * beta) ((a - mu) * (b - nu)) (nu + b)]
    have h1 : (nu + b) * (2 * beta) = (2 * beta) * (nu + b) := Int.mul_comm _ _
    have h2 : (a - mu) * (2 * beta) = (a - mu) * (b - nu) * (nu + b) := by
      rw [← hbm, ← Int.mul_assoc]
    rw [h1, h2]
  · rw [ham, hbn]

/-- **Theorem 2 (Strict Unit-Interval Bounds for `mu + nu > 0`):**
    Whenever `beta > 0`, `a > 0`, `b > 0`, `a^2 = mu^2 + 2*beta`, `b^2 = nu^2 + 2*beta`,
    and the slope separation `mu + nu > 0` holds, we have strictly:
    `0 < (a - mu) * (b - nu) < 2 * beta`,
    so `0 < 1 - (a - mu) * (b - nu) / (2 * beta) < 1`. -/
theorem laplace_strict_unit_bounds (a b mu nu beta : Int)
    (ha_pos : 0 < a) (hb_pos : 0 < b) (hbeta : 0 < beta) (hsep : 0 < mu + nu)
    (ha : a * a = mu * mu + 2 * beta) (hb : b * b = nu * nu + 2 * beta) :
    0 < (a - mu) * (b - nu) ∧ (a - mu) * (b - nu) < 2 * beta := by
  have hdomA := root_dominates a mu beta ha_pos hbeta ha
  have hdomB := root_dominates b nu beta hb_pos hbeta hb
  have hpos : 0 < (a - mu) * (b - nu) := Int.mul_pos hdomA.1 hdomB.1
  have hab_diff : (a - b) * (a + b) = (mu - nu) * (mu + nu) := by
    rw [diff_sq a b, diff_sq mu nu, ha, hb]
    omega
  have hmn_lt : mu - nu < a + b := by omega
  have hmul1 : (mu - nu) * (mu + nu) < (a + b) * (mu + nu) := by
    have hdiff_pos : 0 < (a + b) - (mu - nu) := by omega
    have hp := Int.mul_pos hdiff_pos hsep
    rw [Int.sub_mul] at hp
    omega
  have hmul2 : (a - b) * (a + b) < (mu + nu) * (a + b) := by
    rw [hab_diff]
    have hcomm : (a + b) * (mu + nu) = (mu + nu) * (a + b) := Int.mul_comm _ _
    omega
  have hab_lt : a - b < mu + nu := by
    have hsum_pos : 0 < a + b := by omega
    by_cases hle : mu + nu ≤ a - b
    · have hnn := Int.mul_nonneg (by omega : 0 ≤ (a - b) - (mu + nu)) (by omega : 0 ≤ a + b)
      rw [Int.sub_mul] at hnn
      omega
    · omega
  have ham_lt : a - mu < b + nu := by omega
  have hprod_lt : (a - mu) * (b - nu) < (b + nu) * (b - nu) := by
    have hp := Int.mul_pos (by omega : 0 < (b + nu) - (a - mu)) hdomB.1
    rw [Int.sub_mul] at hp
    omega
  have hbn : (b + nu) * (b - nu) = 2 * beta := by
    rw [Int.mul_comm, diff_sq, hb]
    omega
  exact ⟨hpos, by omega⟩

/-- **Theorem 3 (Sharp Degenerate Boundary at `mu + nu = 0`):**
    When `mu + nu = 0` and `a = b`, `(a - mu) * (b - nu) = 2 * beta` exactly,
    showing `mu + nu > 0` is the exact threshold for positivity of the transform. -/
theorem laplace_degenerate_boundary (a mu beta : Int)
    (ha : a * a = mu * mu + 2 * beta) :
    (a - mu) * (a - (-mu)) = 2 * beta := by
  have h1 : a - (-mu) = a + mu := by omega
  rw [h1, diff_sq, ha]
  omega

#print axioms laplace_rationalization_symmetry
#print axioms laplace_strict_unit_bounds
#print axioms laplace_degenerate_boundary

end BrownianSlopeMaxima
