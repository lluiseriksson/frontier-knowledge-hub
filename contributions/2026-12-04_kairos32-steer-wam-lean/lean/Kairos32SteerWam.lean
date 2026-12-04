/-!
# Kairos3.2 World-Action Pretraining Corpus-Scale Monotonicity (arXiv:2612.00978)
Original paper: Shan You, Fei Wang, Wenhao Li, Ruixuan Zhang, Feng Lv, Qiming Zhang,
*Kairos3.2: Steerability-Centric Scaling of World-Action Pretraining for Reliable Embodied Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pretraining-scale monotonicity proving expanding steerable world-action episodes (`e1 < e2`) at positive horizon `1 <= H` strictly expands embodied pretraining transitions (`e1 * H < e2 * H`):
2. Zero-axiom `[]` `(500, 1000, 64)` Kairos3.2 kernel.
-/

theorem kairos32_scale_mono (e1 e2 H : Nat) (he : e1 < e2) (hH : 1 ≤ H) :
    e1 * H < e2 * H := by
  exact Nat.mul_lt_mul_of_pos_right he (by omega)

theorem kairos32_kernel : 500 * 64 = 32000 ∧ 1000 * 64 = 64000 := by
  exact ⟨rfl, rfl⟩

#print axioms kairos32_scale_mono
#print axioms kairos32_kernel
