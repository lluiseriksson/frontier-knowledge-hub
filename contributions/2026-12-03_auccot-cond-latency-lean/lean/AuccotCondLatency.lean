/-!
# AUC-CoT Action-Uncertainty-Conditioned Reasoning Latency Savings (arXiv:2612.03209)
Original paper: Sehee Kweon, Wooyul Jung, Geunhee Kim, Donghwa Kang, Jiwon Mun, Byoung-Tak Zhang,
*AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal conditional-CoT compute savings proving invoking CoT overhead `c_cot` only on `k <= T` high-uncertainty steps saves exactly `(T - k) * c_cot` relative to unconditional CoT:
2. Zero-axiom `[]` 100-step 22%-trigger AUC-CoT kernel.
-/

theorem auccot_compute_savings (T k cb cc : Nat) (h : k ≤ T) :
    T * cb + k * cc ≤ T * (cb + cc) ∧
    T * (cb + cc) - (T * cb + k * cc) = (T - k) * cc := by
  rw [Nat.mul_add]
  have h1 : k * cc + (T - k) * cc = T * cc := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  exact ⟨by omega, by omega⟩

theorem auccot_kernel : 100 * (10 + 60) - (100 * 10 + 22 * 60) = (100 - 22) * 60 := by
  rfl

#print axioms auccot_compute_savings
#print axioms auccot_kernel
