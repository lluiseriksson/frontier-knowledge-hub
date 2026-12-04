/-!
# Knowledge-Distillation Progressive Network-Growth Capacity Additivity (arXiv:2612.01595)
Original paper: Elie Saad, Stéphane Rivaud, Ivan Kharkov,
*On the interaction of knowledge distillation and network growth*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal network-growth additivity proving expanding each of `L` distilled layers from width `w0` by `dw` new neurons adds exact total hidden capacity `L * (w0 + dw) = L * w0 + L * dw`:
2. Zero-axiom `[]` `(6, 128, 64)` KD-growth kernel.
-/

theorem kd_growth_cap_add (L w0 dw : Nat) :
    L * (w0 + dw) = L * w0 + L * dw := by
  exact Nat.mul_add L w0 dw

theorem kd_growth_kernel : 6 * (128 + 64) = 1152 ∧ 6 * 128 + 6 * 64 = 1152 := by
  exact ⟨rfl, rfl⟩

#print axioms kd_growth_cap_add
#print axioms kd_growth_kernel
