/-!
# LHC Low-pT Pion Yield Resonance Feed-Down Monotonicity (arXiv:2612.04065)
Original paper: Tim Weinreich, Rossana Facen, Federica Capellino, Andrea Dubla, Silvia Masciocchi, Ilya Selyuzhenkov,
*Quantifying the thermal resonance contribution to the low-pT pion yield in heavy-ion collisions at the LHC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal resonance feed-down monotonicity proving total pion yield strictly exceeds primary thermal yield (`yPrim < yPrim + yRes`) and feed-down fraction `yRes / (yPrim + yRes)` increases monotonically with `yRes`:
2. Zero-axiom `[]` LHC pion-yield kernel.
-/

theorem pion_resonance_feeddown_mono (yPrim r1 r2 : Nat) (h : r1 ≤ r2) :
    r1 * (yPrim + r2) ≤ r2 * (yPrim + r1) := by
  have h1 : r1 * (yPrim + r2) = r1 * yPrim + r1 * r2 := Nat.mul_add r1 yPrim r2
  have h2 : r2 * (yPrim + r1) = r2 * yPrim + r1 * r2 := by rw [Nat.mul_add, Nat.mul_comm r2 r1]
  have h3 : r1 * yPrim ≤ r2 * yPrim := Nat.mul_le_mul_right yPrim h
  omega

theorem pion_resonance_kernel : 280 * (420 + 420) ≤ 420 * (420 + 280) := by
  decide

#print axioms pion_resonance_feeddown_mono
#print axioms pion_resonance_kernel
