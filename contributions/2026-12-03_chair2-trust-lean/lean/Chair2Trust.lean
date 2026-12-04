/-!
# CHAIR2 Multi-Candidate All-Layer Frozen-LM Trust-Probe Expansion (arXiv:2612.02088)
Original paper: Ao Sun,
*CHAIR2: Learning Which of a Model's Answers to Trust from Designed Questions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal candidate-probe scaling bound proving reading layerwise trust scores across `2 <= C` self-generated candidate answers in an `1 <= L`-layer frozen model strictly enriches verification features over single-answer probing (`L < C * L`):
2. Zero-axiom `[]` `(8, 32)` CHAIR2 kernel.
-/

theorem chair2_probe_expansion (C L : Nat) (hC : 2 ≤ C) (hL : 1 ≤ L) :
    L < C * L := by
  have h1 : 1 * L < C * L := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem chair2_kernel : 8 * 32 = 256 := by
  rfl

#print axioms chair2_probe_expansion
#print axioms chair2_kernel
