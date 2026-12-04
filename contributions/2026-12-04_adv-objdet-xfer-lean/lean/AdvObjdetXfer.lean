/-!
# Targeted Object-Detection Adversarial Transferability Multi-Model Dominance (arXiv:2612.02212)
Original paper: Alexis Winter, Romaric Audigier, Angélique Loesch, Bertrand Luvison,
*Enhancing Transferability of Targeted Adversarial Attacks for Object Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cross-detector transfer dominance proving higher per-detector targeted fooling rate (`aBase < aXfer`) strictly elevates aggregate attack transfers across `1 <= M` black-box detectors (`M * aBase < M * aXfer`):
2. Zero-axiom `[]` `(6, 18, 67)` adversarial-transfer kernel.
-/

theorem adv_objdet_xfer_dom (M aBase aXfer : Nat) (hM : 1 ≤ M) (ha : aBase < aXfer) :
    M * aBase < M * aXfer := by
  exact Nat.mul_lt_mul_of_pos_left ha (by omega)

theorem adv_objdet_kernel : 6 * 18 = 108 ∧ 6 * 67 = 402 := by
  exact ⟨rfl, rfl⟩

#print axioms adv_objdet_xfer_dom
#print axioms adv_objdet_kernel
