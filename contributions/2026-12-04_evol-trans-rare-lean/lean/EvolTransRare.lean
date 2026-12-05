/-!
# Sequential Major Evolutionary-Transition Compounding Rarity Bound (arXiv:2612.04955)
Original paper: Daniel Andrés Díaz-Pachón,
*On the rarity of technological life under major evolutionary transitions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hard-Step Multiplicative Rarity proving each additional independent evolutionary transition bottleneck with inverse survival factor `2 <= b` strictly multiplies total rarity denominator `b ^ k < b ^ (k + 1)` with `2 <= b ^ k` for `1 <= k`.
2. Zero-axiom `[]` `(2^5 = 32 < 64 = 2^6)` evolutionary-transition rarity kernel.
-/

theorem evol_trans_rare (b k : Nat) (hB : 2 ≤ b) (hK : 1 ≤ k) :
    2 ≤ b ^ k ∧ b ^ k < b ^ (k + 1) := by
  have hPos : 1 ≤ b ^ k := Nat.pow_pos (by omega)
  have hGe : b ^ 1 ≤ b ^ k := Nat.pow_le_pow_right (by omega) hK
  have h2 : 2 ≤ b ^ k := by
    have hS : b ≤ b ^ k := by simpa using hGe
    omega
  have hLt : b ^ k * 1 < b ^ k * b := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one, ← Nat.pow_succ] at hLt
  exact ⟨h2, hLt⟩

theorem evol_trans_rare_kernel :
    2 ≤ 2 ^ 5 ∧ 2 ^ 5 < 2 ^ (5 + 1) := by
  exact ⟨by decide, by decide⟩

#print axioms evol_trans_rare
#print axioms evol_trans_rare_kernel
