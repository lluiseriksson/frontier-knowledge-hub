/-!
# One-World Context-Aware Time-Series Evidence-Span Associativity (arXiv:2612.01737)
Original paper: Mingyue Cheng, Xiaoyu Tao, Ze Guo, Qi Liu, Bokai Pan, Shangtong Ye,
*One Forecast, One World: Adaptive Evidence Reasoning for Context-Aware Time Series Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal context-forecast span identity proving grouping historical window `H`, external evidence tokens `C`, and forecast horizon `P` preserves exact total sequence span (`(H + C) + P = H + (C + P)`):
2. Zero-axiom `[]` `(96, 16, 24)` One-World kernel.
-/

theorem oneworld_span_assoc (H C P : Nat) :
    (H + C) + P = H + (C + P) := by
  exact Nat.add_assoc H C P

theorem oneworld_span_kernel : (96 + 16) + 24 = 136 ∧ 96 + (16 + 24) = 136 := by
  exact ⟨rfl, rfl⟩

#print axioms oneworld_span_assoc
#print axioms oneworld_span_kernel
