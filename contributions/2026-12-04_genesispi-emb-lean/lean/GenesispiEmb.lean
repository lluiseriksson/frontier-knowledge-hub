/-!
# GenesisPi Multi-Teacher Spatial Distillation Convex Envelope (arXiv:2612.05871)
Original paper: Fan Yang, Yipu Wang, Han Wang, Shurong Zheng, Zhaowen Li, Yidong Ma, Jiang Shao, Hao Wu, Chaoyang Zhao, Ming Tang, Feng-Long Xie, Xu Tang, Feilong Chen, Xiaolong Zheng, Jinqiao Wang,
*GenesisPi: Bidirectional Attention and Multi-Teacher Distillation for Embodied Spatial Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-Teacher Distillation Envelope proving weighted teacher targets `w1 * t1 + w2 * t2 + w3 * t3` are bounded above by `(w1 + w2 + w3) * max t1 (max t2 t3)` and below by `(w1 + w2 + w3) * min t1 (min t2 t3)`:
2. Zero-axiom `[]` `(100*76 <= 30*82 + 30*90 + 40*76 <= 100*90)` GenesisPi kernel.
-/

theorem genesispi_emb (w1 w2 w3 t1 t2 t3 : Nat) :
    (w1 + w2 + w3) * min t1 (min t2 t3) ≤ w1 * t1 + w2 * t2 + w3 * t3 ∧
    w1 * t1 + w2 * t2 + w3 * t3 ≤ (w1 + w2 + w3) * max t1 (max t2 t3) := by
  have l1 : w1 * min t1 (min t2 t3) ≤ w1 * t1 := Nat.mul_le_mul_left w1 (by omega)
  have l2 : w2 * min t1 (min t2 t3) ≤ w2 * t2 := Nat.mul_le_mul_left w2 (by omega)
  have l3 : w3 * min t1 (min t2 t3) ≤ w3 * t3 := Nat.mul_le_mul_left w3 (by omega)
  have u1 : w1 * t1 ≤ w1 * max t1 (max t2 t3) := Nat.mul_le_mul_left w1 (by omega)
  have u2 : w2 * t2 ≤ w2 * max t1 (max t2 t3) := Nat.mul_le_mul_left w2 (by omega)
  have u3 : w3 * t3 ≤ w3 * max t1 (max t2 t3) := Nat.mul_le_mul_left w3 (by omega)
  have d1 : (w1 + w2 + w3) * min t1 (min t2 t3) =
      w1 * min t1 (min t2 t3) + w2 * min t1 (min t2 t3) + w3 * min t1 (min t2 t3) := by
    rw [Nat.add_mul, Nat.add_mul]
  have d2 : (w1 + w2 + w3) * max t1 (max t2 t3) =
      w1 * max t1 (max t2 t3) + w2 * max t1 (max t2 t3) + w3 * max t1 (max t2 t3) := by
    rw [Nat.add_mul, Nat.add_mul]
  exact ⟨by omega, by omega⟩

theorem genesispi_emb_kernel :
    (30 + 30 + 40) * min 82 (min 90 76) ≤ 30 * 82 + 30 * 90 + 40 * 76 ∧
    30 * 82 + 30 * 90 + 40 * 76 ≤ (30 + 30 + 40) * max 82 (max 90 76) := by
  exact ⟨by decide, by decide⟩

#print axioms genesispi_emb
#print axioms genesispi_emb_kernel
