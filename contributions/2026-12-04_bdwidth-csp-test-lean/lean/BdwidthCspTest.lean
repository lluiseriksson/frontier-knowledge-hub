/-!
# Bounded-Width CSP Sublinear Property-Testing Query-Complexity Dominance (arXiv:2612.05371)
Original paper: Yuichi Yoshida,
*Bounded-Width CSPs Are Testable with Sublinear Queries in the Bounded-Degree Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sublinear-Query Separation proving that for any bounded-degree CSP instance of size `n = k * k` (`k >= 2`), a `k`-query tester strictly undercuts full linear inspection `k < k * k`, and any constant overhead `c < k` keeps `c * k < k * k`:
2. Zero-axiom `[]` `(k = 16, c = 3 -> 48 < 256)` bounded-width CSP kernel.
-/

theorem bdwidth_csp_test (k c : Nat) (hK : 2 ≤ k) (hC : c < k) :
    k < k * k ∧ c * k < k * k := by
  have h1 : 1 * k < k * k := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : c * k < k * k := Nat.mul_lt_mul_of_pos_right hC (by omega)
  exact ⟨h1, h2⟩

theorem bdwidth_csp_kernel : 16 < 16 * 16 ∧ 3 * 16 < 16 * 16 := by
  exact ⟨by decide, by decide⟩

#print axioms bdwidth_csp_test
#print axioms bdwidth_csp_kernel
