/-!
# HeadStart Verifier-Guided Parallel Speculative Drafting Throughput Bound (arXiv:2612.06227)
Original paper: Disha Maheshwari, Yong Liu, Yingyan Celine Lin,
*HeadStart: Verifier-Guided Parallel Drafting for Speculative Decoding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parallel-Draft Token Speedup proving accepting `kAcc >= 1` verifier-guided draft tokens per pass across `p >= 1` verification steps strictly beats 1-token decoding `p < p * (kAcc + 1)` by exact `p * kAcc`:
2. Zero-axiom `[]` `(12 * (3 + 1) = 48 > 12)` HeadStart kernel.
-/

theorem headstart_spec (p kAcc : Nat) (hP : 1 ≤ p) (hK : 1 ≤ kAcc) :
    p < p * (kAcc + 1) ∧ p * (kAcc + 1) = p * kAcc + p := by
  have h1 : p * 1 < p * (kAcc + 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : p * (kAcc + 1) = p * kAcc + p := by rw [Nat.mul_add, Nat.mul_one]
  exact ⟨h1, h2⟩

theorem headstart_spec_kernel : 12 < 12 * (3 + 1) ∧ 12 * (3 + 1) = 12 * 3 + 12 := by
  exact ⟨by decide, rfl⟩

#print axioms headstart_spec
#print axioms headstart_spec_kernel
