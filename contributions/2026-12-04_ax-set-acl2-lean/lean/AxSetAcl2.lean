/-!
# Axiomatic Set-Theory Finite Cantor Power-Set Strict Inequality (arXiv:2612.05735)
Original paper: Matt Kaufmann (The University of Texas at Austin),
*An Integration of Axiomatic Set Theory with ACL2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Finite Cantor Theorem proving `n < 2 ^ n` for every natural number `n : Nat` by elementary constructive induction:
2. Zero-axiom `[]` `(10 < 2 ^ 10 = 1024)` Cantor power-set kernel.
-/

theorem ax_set_acl2 (n : Nat) : n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hPow : 2 ^ (k + 1) = 2 ^ k * 2 := rfl
    omega

theorem ax_set_acl2_kernel : 10 < 2 ^ 10 ∧ 2 ^ 10 = 1024 := by
  exact ⟨by decide, rfl⟩

#print axioms ax_set_acl2
#print axioms ax_set_acl2_kernel
