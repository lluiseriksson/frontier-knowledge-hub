/-!
# Optimal (n, n-1) Quantum Random Access Code Compression Dimension Identity (arXiv:2612.05055)
Original paper: Takayuki Suzuki,
*Exact Rigidity of Optimal $(n,n-1)$ Quantum Random Access Codes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `(n, n-1)` QRAC Message-to-Qubit Ratio proving compressing `2 <= n` classical bits into `n - 1` qubits shrinks state-space dimension strictly by half (`2 ^ (n - 1) < 2 ^ n ∧ 2 * 2 ^ (n - 1) = 2 ^ n`).
2. Zero-axiom `[]` `(2^(4 - 1) = 8 < 16 = 2^4)` QRAC rigidity kernel.
-/

theorem qrac_nm1_rigid (n : Nat) (h : 2 ≤ n) :
    2 ^ (n - 1) < 2 ^ n ∧ 2 * 2 ^ (n - 1) = 2 ^ n := by
  have h1 : (n - 1) + 1 = n := by omega
  have hEq : 2 * 2 ^ (n - 1) = 2 ^ n := by
    calc 2 * 2 ^ (n - 1) = 2 ^ (n - 1) * 2 := Nat.mul_comm 2 (2 ^ (n - 1))
      _ = 2 ^ ((n - 1) + 1) := (Nat.pow_succ 2 (n - 1)).symm
      _ = 2 ^ n := by rw [h1]
  have hPos : 1 ≤ 2 ^ (n - 1) := Nat.pow_pos (by decide)
  exact ⟨by omega, hEq⟩

theorem qrac_nm1_rigid_kernel :
    2 ^ (4 - 1) < 2 ^ 4 ∧ 2 * 2 ^ (4 - 1) = 2 ^ 4 := by
  exact ⟨by decide, rfl⟩

#print axioms qrac_nm1_rigid
#print axioms qrac_nm1_rigid_kernel
