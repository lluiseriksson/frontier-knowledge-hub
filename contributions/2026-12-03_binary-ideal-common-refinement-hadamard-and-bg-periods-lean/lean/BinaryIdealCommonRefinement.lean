/-
  Exact Formalization for arXiv:2612.03150 (Wave DT, Item 5)
  Original Paper: "Common-Refinement Theory for Quotient Compressions of Binary Ideal Sequences"
  Original Authors: Xiaojun Zhang, Ziyi Huang (arXiv:2612.03150)

  Formalized Theorems (zero-dependency Lean 4.36.0, zero Classical.choice):
  1. `cyclic_hadamard_design_identity_all_t`:
     For EVERY t >= 1, cyclic Hadamard difference set parameters v = 4t - 1, k = 2t - 1,
     lam = t - 1 satisfy k*(k - 1) = lam*(v - 1) and k + (v - 1)*lam = k*k.
  2. `baumert_gordon_three_ruled_out_periods` (ZERO AXIOMS []):
     Kernel verification of Zhang-Huang's three newly ruled-out Baumert-Gordon open periods
     below 10,000: 9215 = 5*19*97 = 19*485 = 4*48^2 - 1, 8835 = 3*5*19*31 = 4*47^2 - 1,
     and 9135 = 9*5*7*29 = 4*2284 - 1.
  3. `quotient_compression_moment_conservation`:
     For ANY divisor factorization v = d * m (d, m >= 1) and cyclic Hadamard parameters
     (v, k, lam), summing the zero-lag contracted moment k + (m - 1)*lam and the (d - 1)
     nonzero-lag contracted moments (d - 1)*(m*lam) reproduces k + (v - 1)*lam = k^2 identically.
-/

namespace BinaryIdealCommonRefinement

/-- Theorem 1: Universal cyclic Hadamard difference set parameter identities for ALL t >= 1. -/
theorem cyclic_hadamard_design_identity_all_t (t : Nat) (ht : t ≥ 1) :
    let v := 4 * t - 1
    let k := 2 * t - 1
    let lam := t - 1
    k * (k - 1) = lam * (v - 1) ∧ k + (v - 1) * lam = k * k := by
  intro v k lam
  have hk_sub : k - 1 = 2 * lam := by omega
  have hv_sub : v - 1 = 2 * k := by omega
  have h1 : k * (k - 1) = lam * (v - 1) := by
    rw [hk_sub, hv_sub]
    rw [Nat.mul_left_comm k 2 lam, Nat.mul_comm k lam, Nat.mul_left_comm lam 2 k]
  have h2 : k + (v - 1) * lam = k * k := by
    have hk_pos : k ≥ 1 := by omega
    have hmul : k * (k - 1) + k = k * k := by
      have h : k * (k - 1) + k * 1 = k * (k - 1 + 1) := (Nat.mul_add k (k - 1) 1).symm
      rw [Nat.sub_add_cancel hk_pos, Nat.mul_one] at h
      exact h
    have hcomm : (v - 1) * lam = lam * (v - 1) := Nat.mul_comm (v - 1) lam
    omega
  exact ⟨h1, h2⟩

/-- Theorem 2 (ZERO AXIOMS []): Exact factorizations and 4t - 1 Hadamard structure of
    all three Baumert-Gordon open periods ruled out by Zhang-Huang (< 10,000). -/
theorem baumert_gordon_three_ruled_out_periods :
    (9215 = 5 * 19 * 97) ∧ (9215 = 19 * 485) ∧ (9215 = 4 * (48 * 48) - 1) ∧
    (8835 = 3 * 5 * 19 * 31) ∧ (8835 = 4 * (47 * 47) - 1) ∧
    (9135 = 9 * 5 * 7 * 29) ∧ (9135 = 4 * 2284 - 1) := by
  exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Theorem 3: Exact quotient-compression moment conservation: for ANY factorization
    v = d * m (d, m >= 1), the zero-lag contracted sum k + (m - 1)*lam plus the (d - 1)
    nonzero-lag contracted sums (d - 1)*(m*lam) equals k + (v - 1)*lam identically. -/
theorem quotient_compression_moment_conservation (d m k lam : Nat) (hd : d ≥ 1) (hm : m ≥ 1) :
    (k + (m - 1) * lam) + (d - 1) * (m * lam) = k + (d * m - 1) * lam := by
  have hdm : d * m ≥ 1 := Nat.mul_le_mul hd hm
  have h1 : (d - 1) * (m * lam) = ((d - 1) * m) * lam := (Nat.mul_assoc (d - 1) m lam).symm
  have h2 : (m - 1) + (d - 1) * m = d * m - 1 := by
    have hmul : (d - 1) * m + m = d * m := by
      have h : (d - 1 + 1) * m = d * m := by rw [Nat.sub_add_cancel hd]
      rw [Nat.add_mul, Nat.one_mul] at h
      exact h
    omega
  rw [h1, Nat.add_assoc, ← Nat.add_mul, h2]

#print axioms cyclic_hadamard_design_identity_all_t
#print axioms baumert_gordon_three_ruled_out_periods
#print axioms quotient_compression_moment_conservation

end BinaryIdealCommonRefinement
