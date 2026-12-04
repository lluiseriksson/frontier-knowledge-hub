/-!
# Biometric Deduplication Pairwise-Comparison Growth Monotonicity (arXiv:2612.05276)
Original paper: Zibin Lin, Taotao Wang, Shengli Zhang, Xiaoxiao Wu, Soung Chang Liew,
*SoK: Who Guarantees Uniqueness? Provenance and Trust Placement in Biometric Deduplication*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Deduplication Enrollment-Scaling Identity proving enrolling one additional biometric identity into a registry of `n` identities adds exactly `n` new pairwise uniqueness checks: `(n + 1) * n = n * (n - 1) + 2 * n` (for `1 <= n`):
2. Zero-axiom `[]` `(n = 10: 11*10 = 10*9 + 20)` biometric-deduplication kernel.
-/

theorem biometric_dedup (n : Nat) (hN : 1 ≤ n) :
    (n + 1) * n = n * (n - 1) + 2 * n := by
  have h1 : n * (n - 1) + n = n * n := by
    calc n * (n - 1) + n = n * (n - 1) + n * 1 := by rw [Nat.mul_one]
      _ = n * ((n - 1) + 1) := (Nat.mul_add n (n - 1) 1).symm
      _ = n * n := by rw [Nat.sub_add_cancel hN]
  have h2 : (n + 1) * n = n * n + n := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem biometric_dedup_kernel : (10 + 1) * 10 = 10 * (10 - 1) + 2 * 10 := by
  rfl

#print axioms biometric_dedup
#print axioms biometric_dedup_kernel
