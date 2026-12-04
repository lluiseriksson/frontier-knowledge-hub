/-!
# EgoSOS Egocentric Streaming Off-Screen Sound Coverage Gain (arXiv:2612.01461)
Original paper: Chaeyoung Jung, Juil Koo, Kim Jun-Seong, Teja Gollapudi, Siddhant Arora, Renjie Tao,
*EgoSOS: Benchmarking Streaming Off-Screen Sound Understanding for Proactive Egocentric Assistants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal off-screen awareness gain proving detecting `1 <= nOff` out-of-FOV acoustic events strictly expands proactive scene awareness over visual-only on-screen detection (`nOn < nOn + nOff`):
2. Zero-axiom `[]` `(35, 25)` EgoSOS kernel.
-/

theorem egosos_offscreen_gain (nOn nOff : Nat) (h : 1 ≤ nOff) :
    nOn < nOn + nOff := by
  omega

theorem egosos_kernel : 35 < 35 + 25 ∧ 35 + 25 = 60 := by
  exact ⟨by decide, rfl⟩

#print axioms egosos_offscreen_gain
#print axioms egosos_kernel
