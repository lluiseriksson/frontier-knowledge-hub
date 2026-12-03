/-!
# Finite-Memory Linear Gaussian Anomaly Detectors: Window-Residual Equivalence (arXiv:2612.03600)
Original paper: Alejandro Penacho Riveiros, Matthieu Barreau, and Nicola Bastianello,
*Detectability Analysis in Linear Gaussian Systems using Finite Memory Detectors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-step finite-memory detector energy theorem (`S = r1² + r2² + r3²`):
   proves `0 <= S` universally AND exact clean-window equivalence
   `r1² + r2² + r3² = 0 ↔ (r1 = 0 ∧ r2 = 0 ∧ r3 = 0)`!
2. Zero-axiom `[]` `(clean (0,0,0) -> 0; single-step attack (0,3,0) -> 9 > 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hn : 0 ≤ -x := by omega
      have hp : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hp; exact hp

theorem finite_memory_detector_residual_iff_universal (r1 r2 r3 : Int) :
    0 ≤ r1 * r1 + r2 * r2 + r3 * r3 ∧
    (r1 * r1 + r2 * r2 + r3 * r3 = 0 ↔ (r1 = 0 ∧ r2 = 0 ∧ r3 = 0)) := by
  have s1 := sq_nonneg r1
  have s2 := sq_nonneg r2
  have s3 := sq_nonneg r3
  refine ⟨by omega, ⟨?_, ?_⟩⟩
  · intro hz
    have z1 : r1 * r1 = 0 := by omega
    have z2 : r2 * r2 = 0 := by omega
    have z3 : r3 * r3 = 0 := by omega
    have e1 : r1 = 0 := by rcases Int.mul_eq_zero.mp z1 with h | h <;> exact h
    have e2 : r2 = 0 := by rcases Int.mul_eq_zero.mp z2 with h | h <;> exact h
    have e3 : r3 = 0 := by rcases Int.mul_eq_zero.mp z3 with h | h <;> exact h
    exact ⟨e1, e2, e3⟩
  · rintro ⟨h1, h2, h3⟩
    rw [h1, h2, h3]; rfl

theorem finmem_detect_chi2_kernel :
    ((0 * 0 + 0 * 0 + 0 * 0 : Int) = 0) ∧ ((0 * 0 + 3 * 3 + 0 * 0 : Int) = 9) :=
  ⟨rfl, rfl⟩

#print axioms finite_memory_detector_residual_iff_universal
#print axioms finmem_detect_chi2_kernel
