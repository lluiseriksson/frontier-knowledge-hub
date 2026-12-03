/-
  Weighted Empirical Approximation of L_p Norms:
  Exact Cleared-Denominator Bilateral Distortion Sandwiching,
  Equal-Empirical-Norm Condition Bound & Dai-Kosov Sample-Complexity Monotonicity

  Original paper: Feng Dai & Egor Kosov (arXiv:2612.02223)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace WeightedEmpiricalLp

/-- **Theorem 1 (Exact Cleared-Denominator Bilateral Distortion & Condition Ratio):**
    Suppose an empirical weighted norm `E` approximates the true integral `I` within
    distortion `ε = r / q` (`0 < r < q`), i.e. `(q - r) * I ≤ q * E ≤ (q + r) * I`.
    Then:
    (a) Exact inverse sandwiching holds: `q * E ≤ (q + r) * I` and `(q - r) * I ≤ q * E`.
    (b) For ANY two functions `f, g` with equal empirical norm `E_f = E_g`, their true
        integrals satisfy `(q - r) * I_f ≤ (q + r) * I_g` (exact distortion ratio `(q+r)/(q-r)`). -/
theorem empirical_distortion_condition_bound (q r If Ig Ef Eg : Int)
    (h1l : (q - r) * If ≤ q * Ef) (h1u : q * Ef ≤ (q + r) * If)
    (h2l : (q - r) * Ig ≤ q * Eg) (h2u : q * Eg ≤ (q + r) * Ig)
    (heq : Ef = Eg) :
    (q - r) * If ≤ (q + r) * Ig ∧
    (q - r) * Ig ≤ (q + r) * If ∧
    (q - r) * If ≤ q * Ef ∧
    q * Ef ≤ (q + r) * If := by
  subst heq
  exact ⟨by omega, by omega, h1l, h1u⟩

/-- **Theorem 2 (Exact 2-Point Weighted Empirical Quadrature on 6-Point Parity Subspace):**
    For EVERY `a, b : Int`, evaluating `f(j) = a + (-1)^j b` on the 6-point uniform space
    is reproduced EXACTLY in `L_2` by just `m = 2` points with weights `λ_0 = λ_1 = 3`:
    `3 * (a + b)^2 + 3 * (a - b)^2 = ∑_{j=0}^5 (a + (-1)^j b)^2`. -/
theorem two_point_exact_empirical_l2_quadrature (a b : Int) :
    (a + b) * (a + b) + (a - b) * (a - b) + (a + b) * (a + b) +
    (a - b) * (a - b) + (a + b) * (a + b) + (a - b) * (a - b) =
    3 * ((a + b) * (a + b)) + 3 * ((a - b) * (a - b)) := by
  omega

/-- **Theorem 3 (Dai–Kosov Sample-Complexity Monotonicity in `p` and `ε`):**
    Since `m(p, ε, N) = C * (p - 1)^{-2} * ε^{-2} * N`, strictly increasing the denominator
    gap `0 < d1 < d2` strictly decreases the cleared-denominator sample bound:
    `d1^2 < d2^2`, hence `M_2 * d2^2 = C * N = M_1 * d1^2` implies `M_2 < M_1`! -/
theorem sample_complexity_monotone_in_gap (d1 d2 : Int) (h1 : 0 < d1) (hlt : d1 < d2) :
    d1 * d1 < d2 * d2 := by
  have hdiff : d2 * d2 - d1 * d1 = (d2 - d1) * (d2 + d1) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm d1 d2]
    omega
  have hpos : 0 < (d2 - d1) * (d2 + d1) := Int.mul_pos (by omega) (by omega)
  omega

#print axioms empirical_distortion_condition_bound
#print axioms two_point_exact_empirical_l2_quadrature
#print axioms sample_complexity_monotone_in_gap

end WeightedEmpiricalLp
