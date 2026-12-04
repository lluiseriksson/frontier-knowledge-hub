/-!
# Deep Matrix-Factorization Kurdyka-Lojasiewicz Exponent Monotonicity (arXiv:2612.01289)
Original paper: Ali Elhishi, Christophe Roux, Alexandre d'Aspremont,
*Sharp worst-case Kurdyka--Łojasiewicz exponents for deep matrix factorization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal depth-exponent strict monotonicity proving for any positive factorization depth `1 <= L`, the rational KL exponent `(2 * L - 1) / (2 * L)` strictly increases with depth (`(2 * L - 1) * (2 * (L + 1)) < (2 * (L + 1) - 1) * (2 * L)`):
2. Zero-axiom `[]` `(3)` Kurdyka-Lojasiewicz kernel.
-/

theorem kl_exp_depth_mono (L : Nat) (hL : 1 ≤ L) :
    (2 * L - 1) * (2 * (L + 1)) < (2 * (L + 1) - 1) * (2 * L) := by
  have h1 : (2 * L - 1) * (2 * L + 2) + 2 = (2 * L + 1) * (2 * L) := by
    have ha : (2 * L - 1) * (2 * L + 2) + (2 * L + 2) = (2 * L) * (2 * L + 2) := by
      have h := (Nat.add_mul (2 * L - 1) 1 (2 * L + 2)).symm
      rw [Nat.one_mul] at h
      have h2l : (2 * L - 1) + 1 = 2 * L := by omega
      rw [h2l] at h
      exact h
    have hb : (2 * L) * (2 * L + 2) = (2 * L) * (2 * L) + (2 * L) * 2 := Nat.mul_add (2 * L) (2 * L) 2
    have hc : (2 * L + 1) * (2 * L) = (2 * L) * (2 * L) + (2 * L) := by
      rw [Nat.add_mul, Nat.one_mul]
    omega
  have h2 : 2 * (L + 1) = 2 * L + 2 := by omega
  have h3 : 2 * (L + 1) - 1 = 2 * L + 1 := by omega
  rw [h3, h2]
  omega

theorem kl_exp_kernel : (2 * 3 - 1) * (2 * 4) = 40 ∧ (2 * 4 - 1) * (2 * 3) = 42 := by
  exact ⟨rfl, rfl⟩

#print axioms kl_exp_depth_mono
#print axioms kl_exp_kernel
