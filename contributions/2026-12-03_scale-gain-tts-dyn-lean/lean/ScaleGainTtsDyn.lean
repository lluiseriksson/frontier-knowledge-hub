/-!
# Scaling Gain Estimator Dynamic Test-Time Compute Allocation Savings (arXiv:2612.02941)
Original paper: Yangchenchen Jin, Yuning Han, Yudong Liu, Yunze Man, Lin Duan, Tamer Kahveci,
*Scaling Gain Estimator: Learning to Allocate Test-Time Compute Dynamically for Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dynamic-TTS sample-allocation bound proving assigning `kl <= kh` samples on `e` low-gain steps and `kh` on `h` high-gain steps saves exactly `e * (kh - kl)` candidate evaluations vs uniform `kh`:
2. Zero-axiom `[]` 100-step dynamic-TTS kernel.
-/

theorem dynamic_tts_eval_savings (e h kl kh : Nat) (hle : kl ≤ kh) :
    e * kl + h * kh ≤ (e + h) * kh ∧
    (e + h) * kh - (e * kl + h * kh) = e * (kh - kl) := by
  rw [Nat.add_mul]
  have h1 : e * kl + e * (kh - kl) = e * kh := by
    rw [← Nat.mul_add, Nat.add_sub_of_le hle]
  exact ⟨by omega, by omega⟩

theorem dynamic_tts_kernel : (75 + 25) * 8 - (75 * 1 + 25 * 8) = 75 * (8 - 1) := by
  rfl

#print axioms dynamic_tts_eval_savings
#print axioms dynamic_tts_kernel
