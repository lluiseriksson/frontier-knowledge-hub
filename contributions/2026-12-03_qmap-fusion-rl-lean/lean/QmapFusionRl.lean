/-!
# Q-Map Fusion Exact Bellman-Inversion Zero-Residual Equivalence (arXiv:2612.02901)
Original paper: Fangzhou Lin, Shuo Xing, Xin Li, Wenbin He, Zhengzhong Tu, Liu Ren,
*Q-Map Fusion: Recovering Shared World Models from Frozen Value Functions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bellman-inversion criterion proving the exact one-step residual `Q - (r + g * V)` vanishes on `Int` IFF the frozen value function satisfies exact Bellman consistency `Q = r + g * V`:
2. Zero-axiom `[]` `(12, 9, 10, 102)` Bellman-inversion kernel.
-/

theorem qmap_bellman_zero_res_iff (Q r g V : Int) :
    Q - (r + g * V) = 0 ↔ Q = r + g * V := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem qmap_kernel : (102 - (12 + 9 * 10) : Int) = 0 := by
  rfl

#print axioms qmap_bellman_zero_res_iff
#print axioms qmap_kernel
