/-!
# LoopDrive Selectively Looped Transformer Parameter-Reuse Savings (arXiv:2612.06316)
Original paper: Haodi Weng, Bohan Li, Tong Zhao, Dongcheng Luo, Zhenxin Diao, Xiwu Chen, Feiyang Tan, Hangning Zhou, Hao Zhao,
*LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Looped-Depth Parameter Savings proving looping one shared transformer block (`1 <= p`) for `k >= 2` effective depth passes strictly uses fewer weights than an unrolled stack `p < k * p` with exact savings `(k - 1) * p`:
2. Zero-axiom `[]` `(600 + 3 * 600 = 4 * 600)` LoopDrive kernel.
-/

theorem loopdrive_aut (k p : Nat) (hK : 2 ≤ k) (hP : 1 ≤ p) :
    p < k * p ∧ p + (k - 1) * p = k * p := by
  have h1 : 1 * p < k * p := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : p + (k - 1) * p = k * p := by
    calc p + (k - 1) * p = 1 * p + (k - 1) * p := by rw [Nat.one_mul]
    _ = (1 + (k - 1)) * p := by rw [← Nat.add_mul]
    _ = k * p := by rw [Nat.add_comm 1 (k - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem loopdrive_aut_kernel : 600 < 4 * 600 ∧ 600 + (4 - 1) * 600 = 4 * 600 := by
  exact ⟨by decide, rfl⟩

#print axioms loopdrive_aut
#print axioms loopdrive_aut_kernel
