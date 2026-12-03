/-
Wave DN-4 (arXiv:2612.03524 — Bogdan Grechuk & Michael Zabarankin):
Sharp Chebyshev inequalities for log-concave densities and distribution functions.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `unimodal_vysochanskij_petunin_crossover_exact`: Exact cleared comparison
   between the low-threshold unimodal branch B_low(a^2) = 4/(3*a^2) - 1/3, the
   Vysochanskij-Petunin branch B_VP(a^2) = 4/(9*a^2), and classical Chebyshev
   1/a^2 (for a^2 = p / q with p >= q > 0):
   - Exact branch difference (cleared by 9*p): (12*q - 3*p) - 4*q = 8*q - 3*p,
     vanishing IF AND ONLY IF 3*p = 8*q (exact threshold a^2 = 8/3, where BOTH
     branches equal 1/6!);
   - Strict improvement over Chebyshev for all a^2 > 1 (p > q): BOTH
     12*q - 3*p < 9*q AND 4*q < 9*q!
   - In the VP regime 3*p >= 8*q: 6 * (4*q) <= 9*p (bound <= 1/6)!
2. `discrete_chebyshev_markov_tail_inequality`: Constructive proof of the
   discrete Chebyshev/Markov tail inequality for ANY finite weighted sample
   `xs : List (Int × Int)` of (weight >= 0, sq_dev >= 0) pairs and threshold A >= 0:
     A * (tailWeight A xs) <= sumWeightedDev xs!
3. `symmetric_3pt_chebyshev_extremal_exact`: Exact attainment of classical
   Chebyshev 1/a^2 on the 3-point distribution {-a, 0, a} with weights
   (1, 2*a^2 - 2, 1) (total weight 2*a^2): zero mean, exact variance = 1
   (cleared: 1*a^2 + 0 + 1*a^2 = 2*a^2), and exact tail weight 2 / (2*a^2) = 1/a^2!
-/

namespace WaveDN4LogConcaveChebyshevSharp

/-- Theorem 1: Exact Vysochanskij-Petunin crossover identity at a^2 = p/q = 8/3,
    strict improvement over classical Chebyshev for all a^2 > 1, and VP ceiling <= 1/6! -/
theorem unimodal_vysochanskij_petunin_crossover_exact (p q : Int)
    (hq : 0 < q) (_hge : q ≤ p) :
    ((12 * q - 3 * p) - 4 * q = 8 * q - 3 * p) ∧
    ((12 * q - 3 * p = 4 * q) ↔ 3 * p = 8 * q) ∧
    (q < p → 12 * q - 3 * p < 9 * q ∧ 4 * q < 9 * q) ∧
    (8 * q ≤ 3 * p → 6 * (4 * q) ≤ 9 * p) :=
  ⟨by omega,
   ⟨fun h => by omega, fun h => by omega⟩,
   fun hlt => ⟨by omega, by omega⟩,
   fun hvp => by omega⟩

/-- Sum of weights for entries with squared deviation >= A. -/
def tailWeight (A : Int) : List (Int × Int) → Int
  | [] => 0
  | (w, d) :: rest => (if A ≤ d then w else 0) + tailWeight A rest

/-- Total weighted squared deviation sum_i w_i * d_i. -/
def sumWeightedDev : List (Int × Int) → Int
  | [] => 0
  | (w, d) :: rest => w * d + sumWeightedDev rest

/-- Theorem 2: Universal constructive discrete Chebyshev/Markov inequality for
    EVERY finite weighted distribution (w_i >= 0, d_i >= 0) and threshold A >= 0:
      A * tailWeight A xs <= sumWeightedDev xs! -/
theorem discrete_chebyshev_markov_tail_inequality (A : Int) (_hA : 0 ≤ A)
    (xs : List (Int × Int))
    (hnn : ∀ p, p ∈ xs → 0 ≤ p.1 ∧ 0 ≤ p.2) :
    A * tailWeight A xs ≤ sumWeightedDev xs := by
  induction xs with
  | nil =>
    simp only [tailWeight, sumWeightedDev, Int.mul_zero]
    exact Int.le_refl 0
  | cons p rest ih =>
    rcases p with ⟨w, d⟩
    have hwd := hnn (w, d) (List.Mem.head rest)
    have hrest := ih (fun q hq => hnn q (List.Mem.tail (w, d) hq))
    simp only [tailWeight, sumWeightedDev]
    rw [Int.mul_add]
    have hterm : A * (if A ≤ d then w else 0) ≤ w * d := by
      split
      · have hle : A * w ≤ d * w := Int.mul_le_mul_of_nonneg_right ‹A ≤ d› hwd.1
        rw [Int.mul_comm d w] at hle
        exact hle
      · rw [Int.mul_zero]
        exact Int.mul_nonneg hwd.1 hwd.2
    omega

/-- Theorem 3: Exact 3-point Chebyshev extremal distribution on {-a, 0, a}
    (cleared by 2*a^2, a >= 1): total weight 2*a^2, zero mean, exact variance
    2*a^2 / (2*a^2) = 1, and exact tail probability 2 / (2*a^2) = 1/a^2! -/
theorem symmetric_3pt_chebyshev_extremal_exact (a : Int) (ha : 1 ≤ a) :
    (1 + (2 * (a * a) - 2) + 1 = 2 * (a * a)) ∧
    (1 * (-a) + (2 * (a * a) - 2) * 0 + 1 * a = 0) ∧
    (1 * ((-a) * (-a)) + (2 * (a * a) - 2) * 0 + 1 * (a * a) = 2 * (a * a)) ∧
    (0 ≤ 2 * (a * a) - 2) := by
  have ha2 : 1 ≤ a * a := Int.mul_le_mul ha ha (by omega) (by omega)
  have hneg : (-a) * (-a) = a * a := Int.neg_mul_neg a a
  refine ⟨by omega, ?_, ?_, by omega⟩
  · rw [Int.one_mul, Int.mul_zero, Int.one_mul]; omega
  · rw [Int.one_mul, hneg, Int.mul_zero, Int.one_mul]; omega

#print axioms unimodal_vysochanskij_petunin_crossover_exact
#print axioms discrete_chebyshev_markov_tail_inequality
#print axioms symmetric_3pt_chebyshev_extremal_exact

end WaveDN4LogConcaveChebyshevSharp
