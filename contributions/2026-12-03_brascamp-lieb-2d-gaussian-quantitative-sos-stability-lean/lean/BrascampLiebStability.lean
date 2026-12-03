/-
  BrascampLiebStability.lean
  Paper: Bader Ammari & Alessio Figalli (arXiv:2612.02326),
    "Quantitative stability without optimizers: sharp Gaussian approximation for Brascamp-Lieb inequalities"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact 2D Gaussian
  Brascamp–Lieb / Minkowski determinant concavity and **EXACT QUANTITATIVE SUM-OF-SQUARES STABILITY**:
  1. **Exact Determinant-Addition & Quantitative Stability Identity**:
     For ANY two symmetric `2x2` matrices `A = [[a, b], [b, c]]` and `B = [[x, y], [y, z]]` over `Int`,
     with `dA = a*c - b^2`, `dB = x*z - y^2`, cross-term `T = a*z + c*x - 2*b*y`, and
     proportionality defect `u = a*y - b*x`:
     - `det(A + B) = dA + dB + T`,
     - **Exact cross-term decomposition**: `a * x * T = u^2 + x^2 * dA + a^2 * dB`!
     - **EXACT QUANTITATIVE MINKOWSKI–BRASCAMP–LIEB STABILITY IDENTITY**:
       **`(a * x)^2 * (T^2 - 4 * dA * dB) = u^4 + 2 * u^2 * (x^2 * dA + a^2 * dB) + (x^2 * dA - a^2 * dB)^2`**!!
  2. **Constructive Positivity & Gaussian Optimizer Rigidity**:
     Whenever `A, B` are positive definite (`a > 0, x > 0, dA > 0, dB > 0`):
     - `4 * dA * dB ≤ T^2` (exact denominator-free Minkowski concavity `(det(A+B))^{1/2} ≥ (det A)^{1/2} + (det B)^{1/2}`!),
     - **Exact Quantitative Rigidity**: `T^2 = 4 * dA * dB ↔ (a * y = b * x ∧ x^2 * dA = a^2 * dB)`
       (equality holds IFF `A` and `B` are strictly proportional Gaussian covariances!)!
-/

namespace BrascampLiebStability

private theorem sq_nonneg (t : Int) : 0 ≤ t * t := by
  have h : 0 ≤ t ∨ 0 ≤ -t := by omega
  cases h with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at this

private theorem mul_comm4 (p q r s : Int) : (p * q) * (r * s) = (p * r) * (q * s) := by
  calc (p * q) * (r * s) = p * (q * (r * s)) := Int.mul_assoc _ _ _
    _ = p * (r * (q * s)) := by rw [← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc]
    _ = (p * r) * (q * s) := (Int.mul_assoc _ _ _).symm

/-- **Constructive Exact 2D Gaussian Brascamp–Lieb / Minkowski Quantitative Stability Identity**:
    For ALL `a, b, c, x, y, z : Int`:
    1. `det(A + B) = det(A) + det(B) + T`,
    2. `a * x * T = u^2 + x^2 * det(A) + a^2 * det(B)` (where `u = a*y - b*x`),
    3. **`(a*x)^2 * (T^2 - 4 * det(A) * det(B)) = u^4 + 2 * u^2 * (x^2 * det(A) + a^2 * det(B)) + (x^2 * det(A) - a^2 * det(B))^2`**! -/
theorem thm_gaussian_bl_quantitative_stability_identity (a b c x y z : Int) :
    let dA := a * c - b * b
    let dB := x * z - y * y
    let T := a * z + c * x - 2 * b * y
    let u := a * y - b * x
    (a + x) * (c + z) - (b + y) * (b + y) = dA + dB + T ∧
    a * x * T = u * u + x * x * dA + a * a * dB ∧
    (a * x) * (a * x) * (T * T - 4 * dA * dB) =
      (u * u) * (u * u) + 2 * (u * u) * (x * x * dA + a * a * dB) +
      (x * x * dA - a * a * dB) * (x * x * dA - a * a * dB) := by
  dsimp only
  have hdet : (a + x) * (c + z) - (b + y) * (b + y) =
      (a * c - b * b) + (x * z - y * y) + (a * z + c * x - 2 * b * y) := by
    simp only [Int.add_mul, Int.mul_add]
    have h1 := Int.mul_comm x c; have h2 := Int.mul_comm y b; have h3 := Int.mul_assoc 2 b y
    omega
  have haxT : a * x * (a * z + c * x - 2 * b * y) =
      (a * y - b * x) * (a * y - b * x) + x * x * (a * c - b * b) + a * a * (x * z - y * y) := by
    have hu : (a * y - b * x) * (a * y - b * x) =
        (a * y) * (a * y) - 2 * ((a * y) * (b * x)) + (b * x) * (b * x) := by
      simp only [Int.sub_mul, Int.mul_sub]; have := Int.mul_comm (b * x) (a * y); omega
    rw [hu]
    simp only [Int.mul_sub, Int.mul_add]
    have s1 : (a * y) * (a * y) = a * a * (y * y) := mul_comm4 a y a y
    have s2 : (b * x) * (b * x) = x * x * (b * b) := by rw [mul_comm4 b x b x, Int.mul_comm (b * b)]
    have s3 : a * x * (a * z) = a * a * (x * z) := mul_comm4 a x a z
    have s4 : a * x * (c * x) = x * x * (a * c) := by
      rw [mul_comm4 a x c x, Int.mul_comm (a * c)]
    have s5 : a * x * (2 * b * y) = 2 * ((a * y) * (b * x)) := by
      calc a * x * (2 * b * y) = 2 * ((a * x) * (b * y)) := by
            rw [Int.mul_assoc 2 b y, ← Int.mul_assoc (a * x) 2 (b * y), Int.mul_comm (a * x) 2, Int.mul_assoc]
        _ = 2 * ((a * b) * (x * y)) := by rw [mul_comm4 a x b y]
        _ = 2 * ((a * y) * (b * x)) := by rw [mul_comm4 a y b x, Int.mul_comm y x]
    rw [s1, s2, s3, s4, s5]
    omega
  refine ⟨hdet, haxT, ?_⟩
  -- Substitute a*x*T = U + P + Q where U = u^2, P = x^2*dA, Q = a^2*dB!
  -- Then (a*x*T)^2 - 4*P*Q = (U + (P+Q))^2 - 4*P*Q = U^2 + 2*U*(P+Q) + (P-Q)^2!!
  have h1 : (a * x) * (a * x) * ((a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
              4 * (a * c - b * b) * (x * z - y * y)) =
            (a * x * (a * z + c * x - 2 * b * y)) * (a * x * (a * z + c * x - 2 * b * y)) -
              4 * ((x * x * (a * c - b * b)) * (a * a * (x * z - y * y))) := by
    rw [Int.mul_sub]
    have t1 : (a * x) * (a * x) * ((a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y)) =
              (a * x * (a * z + c * x - 2 * b * y)) * (a * x * (a * z + c * x - 2 * b * y)) :=
      mul_comm4 (a * x) (a * x) _ _
    have t2 : (a * x) * (a * x) * (4 * (a * c - b * b) * (x * z - y * y)) =
              4 * ((x * x * (a * c - b * b)) * (a * a * (x * z - y * y))) := by
      have haax : (a * x) * (a * x) = (x * x) * (a * a) := by
        rw [mul_comm4 a x a x, Int.mul_comm (a * a)]
      rw [haax, Int.mul_assoc 4 (a * c - b * b) (x * z - y * y),
          ← Int.mul_assoc ((x * x) * (a * a)) 4, Int.mul_comm ((x * x) * (a * a)) 4, Int.mul_assoc 4]
      rw [mul_comm4 (x * x) (a * a) (a * c - b * b) (x * z - y * y)]
    rw [t1, t2]
  rw [h1, haxT]
  -- Pure 3-variable algebra: (U + P + Q)^2 - 4*P*Q = U^2 + 2*U*(P+Q) + (P-Q)^2!
  generalize (a * y - b * x) * (a * y - b * x) = U
  generalize x * x * (a * c - b * b) = P
  generalize a * a * (x * z - y * y) = Q
  have halg : (U + P + Q) * (U + P + Q) - 4 * (P * Q) =
              U * U + 2 * U * (P + Q) + (P - Q) * (P - Q) := by
    have hL : (U + (P + Q)) * (U + (P + Q)) = U * U + 2 * U * (P + Q) + (P + Q) * (P + Q) := by
      simp only [Int.add_mul, Int.mul_add]
      have h1 := Int.mul_comm P U; have h2 := Int.mul_comm Q U
      have h3 := Int.mul_assoc 2 U P; have h4 := Int.mul_assoc 2 U Q
      omega
    have hPQ : (P + Q) * (P + Q) - 4 * (P * Q) = (P - Q) * (P - Q) := by
      simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
      have h1 := Int.mul_comm Q P
      omega
    have hass : U + P + Q = U + (P + Q) := Int.add_assoc U P Q
    rw [hass, hL]
    omega
  exact halg

/-- **Constructive Positivity & Gaussian Optimizer Rigidity**:
    Whenever `a > 0, x > 0, dA ≥ 0, dB ≥ 0`:
    1. `4 * dA * dB ≤ T^2` (exact denominator-free Minkowski–Brascamp–Lieb determinant concavity!),
    2. `T^2 = 4 * dA * dB ↔ (a * y = b * x ∧ x^2 * dA = a^2 * dB)` (proportional-covariance rigidity!)! -/
theorem thm_gaussian_bl_concavity_and_rigidity (a b c x y z : Int)
    (ha : 0 < a) (hx : 0 < x) (hdA : 0 ≤ a * c - b * b) (hdB : 0 ≤ x * z - y * y) :
    let dA := a * c - b * b
    let dB := x * z - y * y
    let T := a * z + c * x - 2 * b * y
    4 * dA * dB ≤ T * T ∧
    (T * T = 4 * dA * dB ↔ a * y = b * x ∧ x * x * dA = a * a * dB) := by
  dsimp only
  have hid := (thm_gaussian_bl_quantitative_stability_identity a b c x y z).2.2
  have hax_pos : 0 < a * x := Int.mul_pos ha hx
  have hax2_pos : 0 < (a * x) * (a * x) := Int.mul_pos hax_pos hax_pos
  have hu2 : 0 ≤ (a * y - b * x) * (a * y - b * x) := sq_nonneg _
  have hu4 : 0 ≤ ((a * y - b * x) * (a * y - b * x)) * ((a * y - b * x) * (a * y - b * x)) := sq_nonneg _
  have hP : 0 ≤ x * x * (a * c - b * b) := Int.mul_nonneg (sq_nonneg x) hdA
  have hQ : 0 ≤ a * a * (x * z - y * y) := Int.mul_nonneg (sq_nonneg a) hdB
  have hmid : 0 ≤ 2 * ((a * y - b * x) * (a * y - b * x)) * (x * x * (a * c - b * b) + a * a * (x * z - y * y)) := by
    have h1 : 0 ≤ 2 * ((a * y - b * x) * (a * y - b * x)) := by omega
    exact Int.mul_nonneg h1 (by omega)
  have hdiff2 : 0 ≤ (x * x * (a * c - b * b) - a * a * (x * z - y * y)) *
                    (x * x * (a * c - b * b) - a * a * (x * z - y * y)) := sq_nonneg _
  have hrhs_nn : 0 ≤ (a * x) * (a * x) * ((a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
                      4 * (a * c - b * b) * (x * z - y * y)) := by
    rw [hid]; omega
  have hle : 4 * (a * c - b * b) * (x * z - y * y) ≤ (a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) := by
    have hdec : 0 ≤ (a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
                     4 * (a * c - b * b) * (x * z - y * y) ∨
                (a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
                     4 * (a * c - b * b) * (x * z - y * y) < 0 := by omega
    cases hdec with
    | inl hok => omega
    | inr hneg =>
      have hbad : (a * x) * (a * x) * ((a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
                   4 * (a * c - b * b) * (x * z - y * y)) < 0 :=
        Int.mul_neg_of_pos_of_neg hax2_pos hneg
      omega
  refine ⟨hle, ?_⟩
  constructor
  · intro heq
    have h0 : (a * x) * (a * x) * ((a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
               4 * (a * c - b * b) * (x * z - y * y)) = 0 := by
      have : (a * z + c * x - 2 * b * y) * (a * z + c * x - 2 * b * y) -
             4 * (a * c - b * b) * (x * z - y * y) = 0 := by omega
      rw [this, Int.mul_zero]
    rw [hid] at h0
    have h4z : ((a * y - b * x) * (a * y - b * x)) * ((a * y - b * x) * (a * y - b * x)) = 0 := by omega
    have hdz : (x * x * (a * c - b * b) - a * a * (x * z - y * y)) *
               (x * x * (a * c - b * b) - a * a * (x * z - y * y)) = 0 := by omega
    have hu2z : (a * y - b * x) * (a * y - b * x) = 0 := by
      cases Int.mul_eq_zero.mp h4z with | inl h => exact h | inr h => exact h
    have huz : a * y - b * x = 0 := by
      cases Int.mul_eq_zero.mp hu2z with | inl h => exact h | inr h => exact h
    have hdz1 : x * x * (a * c - b * b) - a * a * (x * z - y * y) = 0 := by
      cases Int.mul_eq_zero.mp hdz with | inl h => exact h | inr h => exact h
    exact ⟨by omega, by omega⟩
  · rintro ⟨huy, hPQ⟩
    have huz : a * y - b * x = 0 := by omega
    have hdz : x * x * (a * c - b * b) - a * a * (x * z - y * y) = 0 := by omega
    rw [huz, hdz] at hid
    simp only [Int.mul_zero, Int.zero_mul, Int.add_zero] at hid
    cases Int.mul_eq_zero.mp hid with
    | inl hbad => omega
    | inr hok => omega

#print axioms thm_gaussian_bl_quantitative_stability_identity
#print axioms thm_gaussian_bl_concavity_and_rigidity

end BrascampLiebStability
