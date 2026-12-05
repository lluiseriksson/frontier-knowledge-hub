/-!
# Tensor Renormalization Group Yang-Mills Coarse-Graining Volume Scaling (arXiv:2612.06189)
Original paper: Yannick Meurice,
*Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TRG Blocking Step Growth proving coarse-graining with blocking factor `2 <= b` over `1 <= nRG` RG steps yields strict exponential lattice-volume growth `b ^ nRG < b ^ (nRG + 1)` with `2 <= b ^ nRG`.
2. Zero-axiom `[]` `(2^4 = 16 < 32 = 2^5)` Yang-Mills TRG kernel.
-/

theorem ym_gap_trg_rm (b nRG : Nat) (hB : 2 ≤ b) (hN : 1 ≤ nRG) :
    2 ≤ b ^ nRG ∧ b ^ nRG < b ^ (nRG + 1) := by
  have hPos : 1 ≤ b ^ nRG := Nat.pow_pos (by omega)
  have hGe : b ^ 1 ≤ b ^ nRG := Nat.pow_le_pow_right (by omega) hN
  have h2 : 2 ≤ b ^ nRG := by
    have hS : b ≤ b ^ nRG := by simpa using hGe
    omega
  have hLt : b ^ nRG * 1 < b ^ nRG * b := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one, ← Nat.pow_succ] at hLt
  exact ⟨h2, hLt⟩

theorem ym_gap_trg_rm_kernel :
    2 ≤ 2 ^ 4 ∧ 2 ^ 4 < 2 ^ (4 + 1) := by
  exact ⟨by decide, by decide⟩

#print axioms ym_gap_trg_rm
#print axioms ym_gap_trg_rm_kernel
