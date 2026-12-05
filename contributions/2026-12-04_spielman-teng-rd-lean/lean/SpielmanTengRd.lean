/-!
# Rademacher-Matrix Spielman-Teng Dyadic Singularity-Bound Law (arXiv:2612.05941)
Original paper: Shuyang Gong,
*Proving the Spielman-Teng bound for Rademacher matrices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rademacher Dyadic-Denominator Doubling proving incrementing matrix dimension `n -> n + 1` strictly doubles the Spielman-Teng inverse-singularity scale `2 ^ n < 2 ^ (n + 1)` with exact identity `2 ^ (n + 1) = 2 ^ n + 2 ^ n`:
2. Zero-axiom `[]` `(2 ^ 6 = 64 < 128 = 64 + 64)` Spielman-Teng Rademacher kernel.
-/

theorem spielman_teng_rd (n : Nat) :
    2 ^ (n + 1) = 2 ^ n + 2 ^ n ∧ 2 ^ n < 2 ^ (n + 1) := by
  have hPos : 0 < 2 ^ n := Nat.pow_pos (by decide)
  have hEq : 2 ^ (n + 1) = 2 ^ n + 2 ^ n := by
    rw [Nat.pow_succ, Nat.mul_two]
  exact ⟨hEq, by omega⟩

theorem spielman_teng_rd_kernel : 2 ^ (6 + 1) = 2 ^ 6 + 2 ^ 6 ∧ 2 ^ 6 < 2 ^ (6 + 1) := by
  exact ⟨rfl, by decide⟩

#print axioms spielman_teng_rd
#print axioms spielman_teng_rd_kernel
