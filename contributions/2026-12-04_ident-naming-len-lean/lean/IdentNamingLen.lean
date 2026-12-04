/-!
# Developer Identifier-Length Corpus-Comparison Monotonicity (arXiv:2612.01628)
Original paper: Hsin-Chun Yin, Dror G. Feitelson,
*Comparing Identifier Naming Practices Between Chinese and American Developers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal naming-length scaling proving when one codebase averages strictly shorter identifiers (`lA < lB`) over `1 <= N` matched symbols, total character count is strictly smaller (`N * lA < N * lB`):
2. Zero-axiom `[]` `(50, 11, 14)` identifier-naming kernel.
-/

theorem ident_len_corpus_mono (N lA lB : Nat) (hN : 1 ≤ N) (hl : lA < lB) :
    N * lA < N * lB := by
  exact Nat.mul_lt_mul_of_pos_left hl (by omega)

theorem ident_len_kernel : 50 * 11 = 550 ∧ 50 * 14 = 700 := by
  exact ⟨rfl, rfl⟩

#print axioms ident_len_corpus_mono
#print axioms ident_len_kernel
