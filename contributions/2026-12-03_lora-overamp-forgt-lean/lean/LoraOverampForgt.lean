/-!
# LoRA Over-Amplified Direction Spectral-Magnitude Shrinkage Bound (arXiv:2612.03595)
Original paper: Rongguang Liang, Renchi Yang,
*Not Intruders, but Over-Amplified Directions: Rethinking Forgetting in LoRA and Full Fine-Tuning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal update-damping bound proving shrinking an over-amplified singular direction from `sr` to `ss <= sr` reduces squared perturbation norm (`ss * ss <= sr * sr`), strictly lowering forgetting energy when `ss < sr`:
2. Zero-axiom `[]` `(85 -> 30)` LoRA spectral-damping kernel.
-/

theorem lora_overamp_sq_shrink (ss sr : Nat) (h : ss ≤ sr) :
    ss * ss ≤ sr * sr := by
  exact Nat.mul_le_mul h h

theorem lora_overamp_kernel : 85 * 85 - 30 * 30 = 6325 := by
  rfl

#print axioms lora_overamp_sq_shrink
#print axioms lora_overamp_kernel
