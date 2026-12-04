/-!
# Closed-Form Shared-Encoder Multi-Task Parameter Savings (arXiv:2612.00445)
Original paper: Sayan Rakshit,
*One Encoder, Many Nuances: Adding On-Device Text Classification Tasks in Closed Form*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shared-Encoder Parameter Dominance proving sharing one encoder `e >= 1` across `k >= 2` closed-form heads `h` strictly beats `k` separate encoders (`e + k * h < k * (e + h)`):
2. Zero-axiom `[]` `(100, 5, 4)` shared-encoder kernel.
-/

theorem closedform_txt_enc (e h k : Nat) (he : 1 ≤ e) (hk : 2 ≤ k) :
    e + k * h < k * (e + h) := by
  have h1 : k * (e + h) = k * e + k * h := Nat.mul_add k e h
  have h2 : 2 * e ≤ k * e := Nat.mul_le_mul_right e hk
  omega

theorem closedform_txt_kernel : 100 + 4 * 5 < 4 * (100 + 5) ∧ 4 * (100 + 5) = 420 := by
  exact ⟨by decide, rfl⟩

#print axioms closedform_txt_enc
#print axioms closedform_txt_kernel
