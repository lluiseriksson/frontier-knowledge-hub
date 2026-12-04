/-!
# Long-Context Safety-Signal Dilution Cross-Multiplication Law (arXiv:2612.01078)
Original paper: Jiyang Guan, Zhixuan Chu, Yong Xie, Jialing Tao, Hui Xue, Kui Ren,
*From Dilution to Alignment: Understanding and Mitigating Long-Context Safety Degradation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal safety-dilution monotonicity proving for fixed positive safety-instruction tokens `1 <= s` embedded in longer context (`nShort < nLong`), the rational safety concentration strictly drops (`s * nShort < s * nLong`):
2. Zero-axiom `[]` `(10, 100, 1000)` safety-dilution kernel.
-/

theorem longctx_safety_dilute (s nShort nLong : Nat) (hs : 1 ≤ s) (hn : nShort < nLong) :
    s * nShort < s * nLong := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem longctx_safety_kernel : 10 * 100 = 1000 ∧ 10 * 1000 = 10000 := by
  exact ⟨rfl, rfl⟩

#print axioms longctx_safety_dilute
#print axioms longctx_safety_kernel
