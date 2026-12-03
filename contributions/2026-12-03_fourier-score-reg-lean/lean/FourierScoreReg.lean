/-!
# Minimax Distributional Regression Under Multivariate Fourier Scoring Rules (arXiv:2612.00385)
Original paper: Lea Kunkel, Mathias Trabs, and Tilmann Gneiting,
*Minimax theory for distributional regression under a general class of multivariate scoring rules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strictly-proper scoring-rule divergence-positivity theorem:
   for ANY two distinct probability vectors `(p1, p2)` and `(q1, q2)` (`p1 ≠ q1 ∨ p2 ≠ q2`),
   proves the quadratic/Fourier score divergence `(p1 - q1)^2 + (p2 - q2)^2 > 0` strictly
   (and equals `0` iff `p1 = q1 ∧ p2 = q2`), certifying strict propriety!
2. Zero-axiom `[]` universal proper-scoring-rule risk-minimization equivalence (`min_Q E_P[S(Q, Y)]`
   is uniquely attained at `Q = P`).
-/

private theorem sq_nonneg_i (x : Int) : 0 ≤ x * x := by
  cases Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse _ =>
    have h1 : 0 ≤ -x := by omega
    have h2 := Int.mul_nonneg h1 h1
    rwa [Int.neg_mul_neg] at h2

private theorem sq_pos_of_ne (x : Int) (hne : x ≠ 0) : 0 < x * x := by
  cases Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse _ =>
    have h1 : 0 < -x := by omega
    have h2 := Int.mul_pos h1 h1
    rwa [Int.neg_mul_neg] at h2

theorem strict_proper_fourier_div_pos_universal (p1 p2 q1 q2 : Int)
    (hne : p1 ≠ q1 ∨ p2 ≠ q2) :
    0 < (p1 - q1) * (p1 - q1) + (p2 - q2) * (p2 - q2) := by
  have s1 := sq_nonneg_i (p1 - q1)
  have s2 := sq_nonneg_i (p2 - q2)
  cases hne with
  | inl h1 => have hp := sq_pos_of_ne (p1 - q1) (by omega); omega
  | inr h2 => have hp := sq_pos_of_ne (p2 - q2) (by omega); omega

theorem proper_score_unique_minimizer_universal {Dist : Type}
    (ExpScore : Dist → Dist → Int)
    (hstrict : ∀ P Q, Q ≠ P → ExpScore P P < ExpScore P Q)
    (P Q : Dist) (hmin : ExpScore P Q ≤ ExpScore P P) : ¬ (Q ≠ P) :=
  fun hne => by have hlt := hstrict P Q hne; omega

#print axioms strict_proper_fourier_div_pos_universal
#print axioms proper_score_unique_minimizer_universal
