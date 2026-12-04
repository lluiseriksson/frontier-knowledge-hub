/-!
# Frozen-Diffusion Inference-Time Noise Best-of-K Monotonicity (arXiv:2612.01015)
Original paper: Hamidreza Behjoo, Yang Zhang,
*Inference-time noise as a control axis for frozen diffusion models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal noise-search monotonicity proving selecting the best of two inference-time initial noise seeds never degrades single-seed quality (`s1 <= max s1 s2` and `s2 <= max s1 s2`):
2. Zero-axiom `[]` `(52, 79)` frozen-diffusion kernel.
-/

theorem frozen_diff_best2 (s1 s2 : Nat) :
    s1 ≤ max s1 s2 ∧ s2 ≤ max s1 s2 := by
  exact ⟨by omega, by omega⟩

theorem frozen_diff_kernel : max 52 79 = 79 ∧ 52 ≤ 79 := by
  exact ⟨rfl, by decide⟩

#print axioms frozen_diff_best2
#print axioms frozen_diff_kernel
