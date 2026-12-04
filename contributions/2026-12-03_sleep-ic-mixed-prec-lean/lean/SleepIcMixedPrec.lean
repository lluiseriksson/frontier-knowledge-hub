/-!
# Mixed-Precision Sleep-Monitoring IC Bit-Operation Dominance (arXiv:2612.01100)
Original paper: Yuhan Hou, Yaqian Xu, Xinyu Chen, Savanna Blade, He Jia, Andrew Abdel Malak,
*A 65 nm Sleep Monitoring IC with Integrated Multi-Modal Neural Interface and Mixed-Precision Deep Learning Accelerator*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mixed-precision bit-budget reduction proving quantizing weights from `bFull` to `bMix < bFull` strictly cuts total bit operations across `1 <= M` multiply-accumulate units (`M * bMix < M * bFull`):
2. Zero-axiom `[]` `(1024, 4, 16)` sleep-IC kernel.
-/

theorem sleep_ic_mixed_prec_dom (M bMix bFull : Nat) (hM : 1 ≤ M) (hb : bMix < bFull) :
    M * bMix < M * bFull := by
  exact Nat.mul_lt_mul_of_pos_left hb (by omega)

theorem sleep_ic_kernel : 1024 * 4 = 4096 ∧ 1024 * 16 = 16384 := by
  exact ⟨rfl, rfl⟩

#print axioms sleep_ic_mixed_prec_dom
#print axioms sleep_ic_kernel
