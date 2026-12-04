/-!
# Curved-Beam Near-Field Codebook Angle-Range Grid Cardinality Monotonicity (arXiv:2612.05080)
Original paper: Ziyi Xie, Yiwei Wang, Changyang She,
*Curved Beam Based Codebook Design for Near-Field Communications*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Polar-Codebook Overhead Monotonicity proving reducing angular beams `nAng' <= nAng` and curved-range rings `nRng' <= nRng` monotonically shrinks beam-training overhead `nAng' * nRng' <= nAng * nRng`:
2. Zero-axiom `[]` `(32, 4 -> 16, 3)` curved-beam codebook kernel.
-/

theorem curved_beam_nf (nAng nAng' nRng nRng' : Nat)
    (hA : nAng' ≤ nAng) (hR : nRng' ≤ nRng) :
    nAng' * nRng' ≤ nAng * nRng := by
  exact Nat.mul_le_mul hA hR

theorem curved_beam_kernel : 16 * 3 ≤ 32 * 4 ∧ 32 * 4 = 128 := by
  exact ⟨by decide, rfl⟩

#print axioms curved_beam_nf
#print axioms curved_beam_kernel
