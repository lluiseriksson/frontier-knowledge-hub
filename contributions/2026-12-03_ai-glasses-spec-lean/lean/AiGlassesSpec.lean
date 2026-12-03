/-!
# `Seeing Sooner` Speculative Edge-Cloud AI Glasses: Overlap Latency-Savings Theorem (arXiv:2612.01152)
Original paper: Zhengru Fang, Xuanrui Zhu, Yanan Ma, Enqi Zhao, Chenghong Bian, and Yuanliang Sun,
*Seeing Sooner: Speculative Action Execution in Edge-Cloud Collaboration for AI Glasses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speculative edge-cloud overlap theorem (`Te > 0`, `Tc > 0`):
   proves parallel speculative latency `max Te Tc` is STRICTLY faster than sequential `Te + Tc`,
   with EXACT latency saved `(Te + Tc) - max Te Tc = min Te Tc > 0`!
2. Zero-axiom `[]` `(Te = 40 ms, Tc = 300 ms -> spec 300 ms < seq 340 ms, saved = 40 ms)` kernel.
-/

theorem ai_glasses_speculative_overlap_universal (Te Tc : Nat)
    (he : 0 < Te) (hc : 0 < Tc) :
    max Te Tc < Te + Tc ∧ (Te + Tc) - max Te Tc = min Te Tc := by
  rcases Nat.le_total Te Tc with h | h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    exact ⟨by omega, by omega⟩
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    exact ⟨by omega, by omega⟩

theorem ai_glasses_spec_kernel :
    (max 40 300 < 40 + 300) ∧ ((40 + 300) - max 40 300 = min 40 300) :=
  ⟨by decide, rfl⟩

#print axioms ai_glasses_speculative_overlap_universal
#print axioms ai_glasses_spec_kernel
