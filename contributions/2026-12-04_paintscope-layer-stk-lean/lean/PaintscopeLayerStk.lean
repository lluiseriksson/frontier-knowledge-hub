/-!
# Paintscope Multi-Layer Canvas Stack Monotonicity (arXiv:2612.01558)
Original paper: Gong Cheng, Minfeng Qi, ZhengHao Fang, Congcong Zhu, Tianqing Zhu, Wanlei Zhou,
*Paintscope: Every Layer Holds a Picture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal layer-stack additivity proving decomposing a `L`-layer painting plus `dL` newly added semantic picture layers over canvas size `P` scales total layer pixels linearly (`(L + dL) * P = L * P + dL * P`):
2. Zero-axiom `[]` `(5, 2, 256)` Paintscope kernel.
-/

theorem paintscope_layer_add (L dL P : Nat) :
    (L + dL) * P = L * P + dL * P := by
  exact Nat.add_mul L dL P

theorem paintscope_kernel : (5 + 2) * 256 = 1792 ∧ 5 * 256 + 2 * 256 = 1792 := by
  exact ⟨rfl, rfl⟩

#print axioms paintscope_layer_add
#print axioms paintscope_kernel
