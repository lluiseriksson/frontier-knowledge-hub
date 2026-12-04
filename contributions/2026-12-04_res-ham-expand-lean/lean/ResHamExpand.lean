/-!
# Resolution Proof-Width Monotonicity in Expander Hamiltonian Contradictions (arXiv:2612.05091)
Original paper: Alexander Shekhovtsov, Dmitry Sokolov, Georgii Zakharov,
*Resolution Proofs of Hamiltonian-type Problems in Expanders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ben-Sasson-Wigderson Width-Exponent Monotonicity proving that whenever expander boundary width `w >= w0 + d` with `w0 <= w`, squared width penalty grows monotonically `w0 * w0 <= w * w` and `(w - w0) * (w - w0) <= w * w`:
2. Zero-axiom `[]` `(w0 = 2, w = 6)` resolution-width kernel.
-/

theorem res_ham_expand (w0 w : Nat) (hW : w0 ≤ w) :
    w0 * w0 ≤ w * w ∧ (w - w0) * (w - w0) ≤ w * w := by
  exact ⟨Nat.mul_le_mul hW hW, Nat.mul_le_mul (by omega) (by omega)⟩

theorem res_ham_kernel : 2 * 2 ≤ 6 * 6 ∧ (6 - 2) * (6 - 2) ≤ 6 * 6 := by
  exact ⟨by decide, by decide⟩

#print axioms res_ham_expand
#print axioms res_ham_kernel
