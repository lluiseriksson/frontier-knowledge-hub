/-!
# Gaia DR4 RVS Time-Series Statistics: 3-Epoch RV Variance Equivalence (arXiv:2612.02866)
Original paper: A. Lobel, K. Benson, L. Guy, G. M. Seabroke, M. Smith, and P. Sartoretti,
*Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-epoch RV dispersion theorem (`S = (v1 - m)² + (v2 - m)² + (v3 - m)²`):
   proves `0 <= S` universally AND exact constant-RV criterion `S = 0 ↔ (v1 = m ∧ v2 = m ∧ v3 = m)`!
2. Zero-axiom `[]` `(constant (10,10,10) -> 0; binary (8,10,12) -> 8 > 0)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hn : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem gaia_rvs_three_epoch_variance_iff_universal (v1 v2 v3 m : Int) :
    0 ≤ (v1 - m) * (v1 - m) + (v2 - m) * (v2 - m) + (v3 - m) * (v3 - m) ∧
    ((v1 - m) * (v1 - m) + (v2 - m) * (v2 - m) + (v3 - m) * (v3 - m) = 0 ↔
      (v1 = m ∧ v2 = m ∧ v3 = m)) := by
  have s1 := sq_nonneg (v1 - m)
  have s2 := sq_nonneg (v2 - m)
  have s3 := sq_nonneg (v3 - m)
  refine ⟨by omega, ⟨?_, ?_⟩⟩
  · intro hz
    have z1 : (v1 - m) * (v1 - m) = 0 := by omega
    have z2 : (v2 - m) * (v2 - m) = 0 := by omega
    have z3 : (v3 - m) * (v3 - m) = 0 := by omega
    have e1 : v1 = m := by rcases Int.mul_eq_zero.mp z1 with h | h <;> omega
    have e2 : v2 = m := by rcases Int.mul_eq_zero.mp z2 with h | h <;> omega
    have e3 : v3 = m := by rcases Int.mul_eq_zero.mp z3 with h | h <;> omega
    exact ⟨e1, e2, e3⟩
  · rintro ⟨h1, h2, h3⟩
    rw [h1, h2, h3]
    have h0 : m - m = 0 := by omega
    rw [h0, Int.zero_mul]; rfl

theorem gaia_rvs_var_kernel :
    (((10 - 10) * (10 - 10) + (10 - 10) * (10 - 10) + (10 - 10) * (10 - 10) : Int) = 0) ∧
    (((8 - 10) * (8 - 10) + (10 - 10) * (10 - 10) + (12 - 10) * (12 - 10) : Int) = 8) :=
  ⟨rfl, rfl⟩

#print axioms gaia_rvs_three_epoch_variance_iff_universal
#print axioms gaia_rvs_var_kernel
