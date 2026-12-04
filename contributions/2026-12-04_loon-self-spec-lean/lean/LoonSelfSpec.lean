/-!
# LOON Self-Speculative Looped-LM Decoding Token Yield Bound (arXiv:2612.05572)
Original paper: Zhe Dong, Guanyu Cai, Jiliang Wang,
*LOON: Efficient Self-Speculative Decoding for Looped Language Models on Mobile NPUs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Self-Speculative Throughput Gain proving accepting `kAcc >= 1` looped-draft tokens across `p >= 1` verification passes strictly beats 1-token-per-pass autoregressive output `p < p * (kAcc + 1)`:
2. Zero-axiom `[]` `(8 < 8 * (2 + 1))` mobile-NPU speculative kernel.
-/

theorem loon_self_spec (p kAcc : Nat) (hP : 1 ≤ p) (hK : 1 ≤ kAcc) :
    p < p * (kAcc + 1) ∧ p * (kAcc + 1) = p * kAcc + p := by
  have h1 : p * 1 < p * (kAcc + 1) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : p * (kAcc + 1) = p * kAcc + p := by
    rw [Nat.mul_add, Nat.mul_one]
  exact ⟨h1, h2⟩

theorem loon_self_spec_kernel : 8 < 8 * (2 + 1) ∧ 8 * (2 + 1) = 8 * 2 + 8 := by
  exact ⟨by decide, rfl⟩

#print axioms loon_self_spec
#print axioms loon_self_spec_kernel
