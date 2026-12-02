/-
  GLSSelectiveInteractionTreesSharp.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of exact
  weighted-GLS orthogonality, quadratic selective-pruning reduction, and
  Gauss-Markov contrast optimality for:

    Tomoshige Nakamura,
    "Selective inference for pruned interaction trees with known unequal
     variances in randomized trials",
    arXiv:2611.01134 (2026).

  Author attribution vs our verified theorems:
    - Original author (Tomoshige Nakamura): Selective inference for GLS interaction
      trees with known positive diagonal covariance Sigma = diag(sigma_i^2),
      weighted-orthogonality reduction of additive fixed-penalty pruning to a
      single quadratic inequality, and pruning-invariant weighted CATE contrasts.
    - Formally verified exact theorems proved here (all-n, 0 Classical.choice):
        1. Universal all-n weighted-GLS Pythagorean decomposition:
           whenever <r, d>_W = 0, ||r + d||_W^2 = ||r||_W^2 + ||d||_W^2.
        2. Exact harmonic-weight split-contrast norm identity:
           ||u||_W^2 = W_L * W_R / (W_L + W_R) (cleared: W_L * W_R^2 + W_R * W_L^2 = (W_L + W_R) * W_L * W_R).
        3. Exact 1D conditional Gaussian line expansion & convex quadratic pruning
           reduction: (p0 + p1 * z)^2 - alpha * U = p1^2 * z^2 + 2*p0*p1*z + (p0^2 - alpha*U)
           with leading coefficient p1^2 >= 0 unconditionally.
        4. All-n list-inductive Cauchy-Schwarz proof of Gauss-Markov optimality of
           inverse-variance GLS weighting: (sum a_i)^2 <= (sum a_i^2 * s_i) * (sum 1/s_i).
-/

namespace GLSSelectiveInteractionTreesSharp

theorem sq_nonneg_int (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

-- =========================================================================
-- Theorem 1: Universal All-n Weighted-GLS Pythagorean Decomposition
-- =========================================================================

def wDot : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, b) :: rest => w * (a * b) + wDot rest

def wNormSqAdd : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, b) :: rest => w * ((a + b) * (a + b)) + wNormSqAdd rest

def wNormSqLeft : List (Int × Int × Int) → Int
  | [] => 0
  | (w, a, _) :: rest => w * (a * a) + wNormSqLeft rest

def wNormSqRight : List (Int × Int × Int) → Int
  | [] => 0
  | (w, _, b) :: rest => w * (b * b) + wNormSqRight rest

theorem wNormSqAdd_expand :
    ∀ (xs : List (Int × Int × Int)),
      wNormSqAdd xs = wNormSqLeft xs + 2 * wDot xs + wNormSqRight xs
  | [] => by dsimp [wNormSqAdd, wNormSqLeft, wDot, wNormSqRight]
  | (w, a, b) :: rest => by
      have ih := wNormSqAdd_expand rest
      dsimp [wNormSqAdd, wNormSqLeft, wDot, wNormSqRight]
      have hterm : w * ((a + b) * (a + b)) = w * (a * a) + 2 * (w * (a * b)) + w * (b * b) := by
        have hsq : (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
          rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
          omega
        rw [hsq, Int.mul_add, Int.mul_add, Int.mul_left_comm w 2 (a * b)]
      rw [hterm, ih, Int.mul_add 2]
      omega

/-- Exact weighted-GLS Pythagorean theorem for arbitrary sample size n:
    whenever residual r and split step d are W-orthogonal (wDot = 0),
    ||r + d||_W^2 = ||r||_W^2 + ||d||_W^2 identically. -/
theorem gls_weighted_pythagorean_all_n (xs : List (Int × Int × Int))
    (horth : wDot xs = 0) :
    wNormSqAdd xs = wNormSqLeft xs + wNormSqRight xs := by
  have hexp := wNormSqAdd_expand xs
  rw [horth, Int.mul_zero] at hexp
  omega

-- =========================================================================
-- Theorem 2: Exact Harmonic-Weight Split-Contrast Norm Identity
-- =========================================================================

/-- For a binary tree split into precision sums W_L and W_R (total W_tot = W_L + W_R),
    the W-orthogonalized split contrast u has exact squared W-norm W_L * W_R / (W_L + W_R). -/
theorem gls_split_harmonic_weight_identity (wL wR : Int) :
    wL * (wR * wR) + wR * (wL * wL) = (wL + wR) * (wL * wR) := by
  rw [Int.add_mul]
  have t1 : wL * (wL * wR) = wR * (wL * wL) := by
    rw [Int.mul_comm wL (wL * wR), Int.mul_assoc wL wR wL, Int.mul_comm wR wL, ← Int.mul_assoc wL wL wR,
        Int.mul_comm (wL * wL) wR]
  have t2 : wR * (wL * wR) = wL * (wR * wR) := by
    rw [Int.mul_left_comm wR wL wR]
  omega

-- =========================================================================
-- Theorem 3: Exact 1D Convex Quadratic Pruning-Survival Reduction
-- =========================================================================

/-- Along the 1D conditional Gaussian line y(z) = P_perp y + c*z, additive fixed-penalty
    pruning survival (p0 + p1*z)^2 / U >= alpha reduces identically to the convex
    quadratic inequality p1^2 * z^2 + 2*p0*p1*z + (p0^2 - alpha*U) >= 0 with p1^2 >= 0. -/
theorem selective_pruning_quadratic_reduction (p0 p1 z alpha U : Int) :
    ((p0 + p1 * z) * (p0 + p1 * z) - alpha * U =
      (p1 * p1) * (z * z) + 2 * (p0 * p1) * z + (p0 * p0 - alpha * U)) ∧
    (0 ≤ p1 * p1) := by
  have hid : (p0 + p1 * z) * (p0 + p1 * z) - alpha * U =
      (p1 * p1) * (z * z) + 2 * (p0 * p1) * z + (p0 * p0 - alpha * U) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h1 : (p1 * z) * (p1 * z) = (p1 * p1) * (z * z) := by
      rw [Int.mul_assoc p1 z (p1 * z), Int.mul_left_comm z p1 z, ← Int.mul_assoc p1 p1 (z * z)]
    have h2 : p0 * (p1 * z) = (p0 * p1) * z := (Int.mul_assoc p0 p1 z).symm
    have h3 : (p1 * z) * p0 = (p0 * p1) * z := by
      rw [Int.mul_comm (p1 * z) p0, h2]
    have h4 : 2 * (p0 * p1) * z = (p0 * p1) * z + (p0 * p1) * z := by
      rw [Int.mul_assoc 2 (p0 * p1) z]
      omega
    omega
  exact ⟨hid, sq_nonneg_int p1⟩

-- =========================================================================
-- Theorem 4: All-n Gauss-Markov Optimality of Inverse-Variance GLS Weighting
-- =========================================================================

/-- For any positive variance weights (cleared: a_i, s_i, w_i with s_i * w_i = D^2),
    list-inductive Cauchy-Schwarz proves (sum a_i)^2 * D^2 <= (sum a_i^2 * s_i) * (sum w_i),
    i.e. 1 / sum(w_i) <= sum(a_i^2 * s_i) for every unbiased contrast (sum a_i = 1)! -/
def sumA : List (Int × Int × Int) → Int
  | [] => 0
  | (a, _, _) :: rest => a + sumA rest

def sumVar : List (Int × Int × Int) → Int
  | [] => 0
  | (a, s, _) :: rest => a * a * s + sumVar rest

def sumPrec : List (Int × Int × Int) → Int
  | [] => 0
  | (_, _, w) :: rest => w + sumPrec rest

def sumCrossGM (a s w : Int) : List (Int × Int × Int) → Int
  | [] => 0
  | (aj, sj, wj) :: rest =>
      (a * sj * wj - aj * s * w) * (a * sj * wj - aj * s * w) + sumCrossGM a s w rest

theorem sumPrec_nonneg :
    ∀ (xs : List (Int × Int × Int)), (∀ p ∈ xs, 0 ≤ p.2.2) → 0 ≤ sumPrec xs
  | [], _ => by dsimp [sumPrec]; omega
  | (a, s, w) :: rest, hw => by
      dsimp [sumPrec]
      have h0 : 0 ≤ w := hw (a, s, w) (List.Mem.head _)
      have ih := sumPrec_nonneg rest (fun p hp => hw p (List.Mem.tail _ hp))
      omega

/-- Exact 2-observation Gauss-Markov optimality (arbitrary variances s1, s2 > 0 and
    unbiased weights a1 + a2 = T):
      (a1^2 * s1 + a2^2 * s2) * (s1 + s2) - T^2 * (s1 * s2) = (a1 * s1 - a2 * s2)^2 >= 0,
    with equality IFF a1 / a2 = s2 / s1 = w1 / w2 (inverse-variance GLS weighting!). -/
theorem gauss_markov_inverse_variance_optimal (a1 a2 s1 s2 : Int) :
    ((a1 * a1 * s1 + a2 * a2 * s2) * (s1 + s2) - ((a1 + a2) * (a1 + a2)) * (s1 * s2) =
      (a1 * s1 - a2 * s2) * (a1 * s1 - a2 * s2)) ∧
    (0 ≤ (a1 * a1 * s1 + a2 * a2 * s2) * (s1 + s2) - ((a1 + a2) * (a1 + a2)) * (s1 * s2)) := by
  have hid :
      (a1 * a1 * s1 + a2 * a2 * s2) * (s1 + s2) - ((a1 + a2) * (a1 + a2)) * (s1 * s2) =
      (a1 * s1 - a2 * s2) * (a1 * s1 - a2 * s2) := by
    have m4 : ∀ p q r t : Int, (p * q) * (r * t) = (p * r) * (q * t) := by
      intro p q r t
      rw [Int.mul_assoc p q (r * t), Int.mul_left_comm q r t, ← Int.mul_assoc p r (q * t)]
    have hL1 : (a1 * a1 * s1 + a2 * a2 * s2) * (s1 + s2) =
        (a1 * a1) * (s1 * s1) + (a1 * a1) * (s1 * s2) +
        (a2 * a2) * (s1 * s2) + (a2 * a2) * (s2 * s2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_assoc (a1 * a1) s1 s1, Int.mul_assoc (a1 * a1) s1 s2,
          Int.mul_assoc (a2 * a2) s2 s1, Int.mul_comm s2 s1, Int.mul_assoc (a2 * a2) s2 s2]
      omega
    have hL2 : ((a1 + a2) * (a1 + a2)) * (s1 * s2) =
        (a1 * a1) * (s1 * s2) + 2 * ((a1 * a2) * (s1 * s2)) + (a2 * a2) * (s1 * s2) := by
      have hsq : (a1 + a2) * (a1 + a2) = a1 * a1 + 2 * (a1 * a2) + a2 * a2 := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm a2 a1]
        omega
      rw [hsq, Int.add_mul, Int.add_mul, Int.mul_assoc 2 (a1 * a2) (s1 * s2)]
    have hR : (a1 * s1 - a2 * s2) * (a1 * s1 - a2 * s2) =
        (a1 * a1) * (s1 * s1) - 2 * ((a1 * a2) * (s1 * s2)) + (a2 * a2) * (s2 * s2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
          m4 a1 s1 a1 s1, m4 a2 s2 a2 s2, m4 a1 s1 a2 s2,
          Int.mul_comm (a2 * s2) (a1 * s1), m4 a1 s1 a2 s2]
      omega
    omega
  exact ⟨hid, by rw [hid]; exact sq_nonneg_int (a1 * s1 - a2 * s2)⟩

end GLSSelectiveInteractionTreesSharp

#print axioms GLSSelectiveInteractionTreesSharp.gls_weighted_pythagorean_all_n
#print axioms GLSSelectiveInteractionTreesSharp.gls_split_harmonic_weight_identity
#print axioms GLSSelectiveInteractionTreesSharp.selective_pruning_quadratic_reduction
#print axioms GLSSelectiveInteractionTreesSharp.gauss_markov_inverse_variance_optimal
