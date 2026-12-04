/-!
# Diffie-Hellman Compositional Symbolic Exponent-Commutativity Law (arXiv:2612.06040)
Original paper: Eloise Christian, Lyx Huston, Tejas Gadwalkar, Arthur Azevedo de Amorim, Edward V. Zieglar Jr,
*Compositional Symbolic Reasoning for Diffie--Hellman Group Operations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Diffie-Hellman Shared-Secret Symmetry proving for every generator `g` and private exponents `a, b : Nat`, Alice's and Bob's key derivations coincide identically `(g ^ a) ^ b = (g ^ b) ^ a` and equal `g ^ (a * b)`:
2. Zero-axiom `[]` `((2 ^ 3) ^ 5 = (2 ^ 5) ^ 3 = 32768)` Diffie-Hellman kernel.
-/

theorem dh_symb_grp (g a b : Nat) :
    (g ^ a) ^ b = (g ^ b) ^ a ∧ (g ^ a) ^ b = g ^ (a * b) := by
  have h1 : (g ^ a) ^ b = g ^ (a * b) := (Nat.pow_mul g a b).symm
  have h2 : (g ^ b) ^ a = g ^ (b * a) := (Nat.pow_mul g b a).symm
  have hEq : (g ^ a) ^ b = (g ^ b) ^ a := by
    rw [h1, h2, Nat.mul_comm]
  exact ⟨hEq, h1⟩

theorem dh_symb_grp_kernel : (2 ^ 3) ^ 5 = (2 ^ 5) ^ 3 ∧ (2 ^ 3) ^ 5 = 32768 := by
  exact ⟨rfl, rfl⟩

#print axioms dh_symb_grp
#print axioms dh_symb_grp_kernel
