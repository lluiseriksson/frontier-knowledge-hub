/-!
# Shared System-Prompt KV-Cache Pinning Memory Dominance (arXiv:2612.00909)
Original paper: Hriday Ampavatina, Magdalini Eirinaki,
*Evaluating KV-Cache Eviction Policies for LLM Agents: The Effect on the Shared System Prompt*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shared-prefix pinning dominance proving pinning `1 <= lSys` shared system-prompt KV entries once across `2 <= A` concurrent agents strictly saves KV cache relative to per-agent duplication (`lSys + A * lUsr < A * (lSys + lUsr)`):
2. Zero-axiom `[]` `(256, 8, 128)` KV-pinning kernel.
-/

theorem kv_sys_pin_dom (lSys A lUsr : Nat) (hs : 1 ≤ lSys) (hA : 2 ≤ A) :
    lSys + A * lUsr < A * (lSys + lUsr) := by
  rw [Nat.mul_add]
  have h1 : 1 * lSys < A * lSys := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  omega

theorem kv_sys_pin_kernel : 256 + 8 * 128 = 1280 ∧ 8 * (256 + 128) = 3072 := by
  exact ⟨rfl, rfl⟩

#print axioms kv_sys_pin_dom
#print axioms kv_sys_pin_kernel
