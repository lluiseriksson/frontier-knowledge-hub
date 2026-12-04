/-!
# Multi-Camera Multi-Illuminant White-Balance Gain Consensus Bound (arXiv:2612.05766)
Original paper: Sara Lumbreras-Navarro, David Serrano-Lozano, Michael S. Brown, Maria Vanrell, Javier Vazquez-Corral,
*Multi-Camera for Multi-Illuminant White Balance*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dual-Camera Illuminant Consensus Envelope proving weighted illuminant gain `w1 * g1 + w2 * g2` stays bounded between `(w1 + w2) * min g1 g2` and `(w1 + w2) * max g1 g2`:
2. Zero-axiom `[]` `(100 * 110 <= 50 * 110 + 50 * 130 <= 100 * 130)` white-balance kernel.
-/

theorem mcam_white_bal (w1 w2 g1 g2 : Nat) :
    (w1 + w2) * min g1 g2 ≤ w1 * g1 + w2 * g2 ∧
    w1 * g1 + w2 * g2 ≤ (w1 + w2) * max g1 g2 := by
  have hL1 : w1 * min g1 g2 ≤ w1 * g1 := Nat.mul_le_mul_left w1 (by omega)
  have hL2 : w2 * min g1 g2 ≤ w2 * g2 := Nat.mul_le_mul_left w2 (by omega)
  have hU1 : w1 * g1 ≤ w1 * max g1 g2 := Nat.mul_le_mul_left w1 (by omega)
  have hU2 : w2 * g2 ≤ w2 * max g1 g2 := Nat.mul_le_mul_left w2 (by omega)
  have hD1 : (w1 + w2) * min g1 g2 = w1 * min g1 g2 + w2 * min g1 g2 := Nat.add_mul w1 w2 _
  have hD2 : (w1 + w2) * max g1 g2 = w1 * max g1 g2 + w2 * max g1 g2 := Nat.add_mul w1 w2 _
  exact ⟨by omega, by omega⟩

theorem mcam_white_bal_kernel :
    (50 + 50) * min 110 130 ≤ 50 * 110 + 50 * 130 ∧
    50 * 110 + 50 * 130 ≤ (50 + 50) * max 110 130 := by
  exact ⟨by decide, by decide⟩

#print axioms mcam_white_bal
#print axioms mcam_white_bal_kernel
